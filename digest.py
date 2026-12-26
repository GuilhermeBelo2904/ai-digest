from datetime import datetime, timezone
from email.utils import format_datetime
import hashlib
import html
import json
from pathlib import Path
import re

import feedparser
import requests
import yaml
from google import genai

STATE_PATH = Path("state/seen_ids.json")
RSS_PATH = Path("docs/feed.xml")
SITE_URL = "https://GuilhermeBelo2904.github.io/ai-digest/"


def load_seen() -> set[str]:
    if not STATE_PATH.exists():
        return set()
    return set(json.loads(STATE_PATH.read_text(encoding="utf-8")))


def save_seen(seen: set[str]) -> None:
    STATE_PATH.parent.mkdir(parents=True, exist_ok=True)
    trimmed = sorted(seen)[-5000:]
    STATE_PATH.write_text(json.dumps(trimmed, indent=2), encoding="utf-8")


def fetch_article_excerpt(url: str, max_chars: int = 2500) -> str:
    """Tenta extrair texto legível da página para o Gemini resumir mais a fundo."""
    if not url or not url.startswith(("http://", "https://")):
        return ""
    try:
        resp = requests.get(
            url,
            timeout=8,
            headers={"User-Agent": "Mozilla/5.0 (compatible; AI-CV-Digest/1.0)"},
        )
        if resp.status_code != 200 or "text/html" not in resp.headers.get("Content-Type", ""):
            return ""
        text = resp.text
        # Remove scripts, styles e tags HTML simples
        text = re.sub(r"<(script|style)[^>]*>.*?</\1>", " ", text, flags=re.S | re.I)
        text = re.sub(r"<[^>]+>", " ", text)
        text = html.unescape(re.sub(r"\s+", " ", text)).strip()
        return text[:max_chars]
    except Exception:
        return ""


def score_item(text: str, boost_kw: list[str], exclude_kw: list[str], weight: float) -> float:
    low = text.lower()
    if any(bad.lower() in low for bad in exclude_kw):
        return -1.0
    hits = sum(1 for kw in boost_kw if kw.lower() in low)
    return hits * weight


def collect_items_by_category(config: dict) -> dict[str, list[dict]]:
    seen = load_seen()
    settings = config.get("settings", {})
    default_max = settings.get("max_items_per_feed_default", 20)
    strict_cats = set(settings.get("strict_keyword_filter_categories", []))
    boost_kw = config.get("keywords_boost", [])
    exclude_kw = config.get("exclude_keywords", [])

    by_category: dict[str, list[dict]] = {}

    for category, feed_list in config.get("feeds", {}).items():
        candidates = []
        for feed_cfg in feed_list:
            if not feed_cfg.get("enabled", True):
                continue
            url = feed_cfg["url"]
            weight = float(feed_cfg.get("weight", 1.0))
            max_items = int(feed_cfg.get("max_items", default_max))

            parsed = feedparser.parse(url)
            for entry in parsed.entries[:max_items]:
                raw_id = entry.get("id") or entry.get("link") or entry.get("title", "")
                item_hash = hashlib.sha256(raw_id.encode("utf-8")).hexdigest()[:16]
                if item_hash in seen:
                    continue

                title = entry.get("title", "").strip()
                summary = entry.get("summary", "").strip()[:800]
                link = entry.get("link", "").strip()

                score = score_item(f"{title} {summary}", boost_kw, exclude_kw, weight)
                if score < 0:
                    continue
                if category in strict_cats and score == 0:
                    continue

                seen.add(item_hash)
                candidates.append({
                    "category": category,
                    "source": feed_cfg.get("name", url),
                    "title": title,
                    "link": link,
                    "summary": summary,
                    "score": round(score, 2),
                })

        if candidates:
            candidates.sort(key=lambda x: x["score"], reverse=True)
            top = candidates[:6]  # limite por tópico para manter qualidade e velocidade
            for item in top:
                excerpt = fetch_article_excerpt(item["link"])
                if excerpt:
                    item["article_excerpt"] = excerpt
            by_category[category] = top

    save_seen(seen)
    return by_category


def summarize_category_html(client: genai.Client, category_label: str, items: list[dict]) -> str:
    payload = json.dumps(items, ensure_ascii=False)
    prompt = (
        f"És curador técnico para um estudante de MEI (NOVA FCT), especialização em AI "
        f"e minor em Computer Vision. Produz a notícia do tópico **{category_label}** "
        "em português europeu correto.\n\n"
        "REGRAS DE FORMATO:\n"
        "- Responde APENAS em HTML simples e limpo (tags permitidas: <h3>, <h4>, <p>, <ul>, <li>, <strong>, <a>).\n"
        "- Não uses ```html nem JSON nem Markdown.\n"
        "- Para CADA item relevante do JSON, cria uma secção com:\n"
        "  1. Título em <h4>\n"
        "  2. Uma lista <ul> com 3 a 4 <li> detalhados cobrindo: o que é/aconteceu, "
        "como funciona ou qual é o ponto técnico/polémico, e porque importa.\n"
        "  3. Um <p> final com <a href=\"URL\">Ler fonte completa</a>.\n"
        "- Baseia-te apenas no conteúdo do JSON (`summary` e `article_excerpt`). Não inventes factos.\n\n"
        f"ITENS:\n{payload}"
    )
    interaction = client.interactions.create(
        model="gemini-3.5-flash-lite",
        input=prompt,
    )
    text = (interaction.output_text or "").strip()
    # Converte *italico* solto para <em>italico</em>
    text = re.sub(r"\*([^*\n]+)\*", r"<em>\1</em>", text)
    # Salvaguarda se o modelo esquecer de fechar o <a href="..."> antes de </p>
    text = re.sub(
        r'<p><a href="([^"]+)</p>',
        r'<p><a href="\1">Ler fonte completa</a></p>',
        text,
    )
    if text.startswith("```"):
        lines = text.splitlines()
        if lines and lines[0].startswith("```"):
            lines = lines[1:]
        if lines and lines[-1].startswith("```"):
            lines = lines[:-1]
        text = "\n".join(lines).strip()
    return text


def write_rss_feed(topic_entries: list[tuple[str, str]]) -> None:
    RSS_PATH.parent.mkdir(parents=True, exist_ok=True)
    now = datetime.now(timezone.utc)
    now_rfc = format_datetime(now)
    date_str = now.strftime("%Y-%m-%d")
    run_stamp = now.strftime("%Y%m%d-%H%M%S")

    items_xml = []
    for label, html_body in topic_entries:
        slug = re.sub(r"[^a-z0-9]+", "-", label.lower()).strip("-")
        safe_body = html_body.replace("]]>", "]]]]><![CDATA[>")
        items_xml.append(
            f"""    <item>
      <title>{html.escape(label)} ({date_str})</title>
      <link>{html.escape(SITE_URL)}</link>
      <guid isPermaLink="false">digest-{slug}-{run_stamp}</guid>
      <pubDate>{now_rfc}</pubDate>
      <description><![CDATA[{safe_body}]]></description>
    </item>"""
        )

    xml_content = f"""<?xml version="1.0" encoding="UTF-8"?>
<rss version="2.0">
  <channel>
    <title>MEI AI &amp; CV Daily Digest</title>
    <link>{html.escape(SITE_URL)}</link>
    <description>Resumos detalhados diários por tópico curados com Gemini</description>
{chr(10).join(items_xml)}
  </channel>
</rss>
"""
    RSS_PATH.write_text(xml_content, encoding="utf-8")


def main() -> None:
    config = yaml.safe_load(Path("sources.yml").read_text(encoding="utf-8"))
    by_cat = collect_items_by_category(config)
    if not by_cat:
        print("Sem itens novos hoje.")
        return

    labels = {
        "research": "Investigação (CV, 3D & AI)",
        "models_and_engineering": "Modelos & Pesos Abertos",
        "tools_and_infra": "Engenharia, Frameworks & Inferência",
        "general_news": "Notícias Gerais & Polémicas de AI",
    }

    client = genai.Client()
    topic_entries = []
    md_preview = []

    for cat, items in by_cat.items():
        label = labels.get(cat, cat)
        print(f"A resumir tópico: {label} ({len(items)} itens)...")
        html_body = summarize_category_html(client, label, items)
        if html_body:
            topic_entries.append((label, html_body))
            md_preview.append(f"## {label}\n\n{html_body}\n")

    if topic_entries:
        write_rss_feed(topic_entries)
        Path("digest_latest.md").write_text("\n".join(md_preview), encoding="utf-8")
        print(f"RSS atualizado com {len(topic_entries)} tópicos.")


if __name__ == "__main__":
    main()
