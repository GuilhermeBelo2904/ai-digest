from datetime import datetime, timezone
from email.utils import format_datetime
import hashlib
import json
import os
from pathlib import Path
import xml.etree.ElementTree as ET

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


def score_item(text: str, boost_kw: list[str], exclude_kw: list[str], weight: float) -> float:
    low = text.lower()
    if any(bad.lower() in low for bad in exclude_kw):
        return -1.0
    hits = sum(1 for kw in boost_kw if kw.lower() in low)
    return hits * weight


def collect_items(config: dict) -> list[dict]:
    seen = load_seen()
    settings = config.get("settings", {})
    default_max = settings.get("max_items_per_feed_default", 20)
    strict_cats = set(settings.get("strict_keyword_filter_categories", []))
    max_total = settings.get("max_total_items_to_llm", 80)

    boost_kw = config.get("keywords_boost", [])
    exclude_kw = config.get("exclude_keywords", [])
    candidates = []

    for category, feed_list in config.get("feeds", {}).items():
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
                summary = entry.get("summary", "").strip()[:500]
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

    save_seen(seen)
    candidates.sort(key=lambda x: x["score"], reverse=True)
    return candidates[:max_total]


def summarize_with_gemini(items: list[dict], sections: list[str]) -> str:
    client = genai.Client()
    payload = json.dumps(items, ensure_ascii=False)
    sections_txt = ", ".join(sections) if sections else (
        "Investigação (CV/AI), Modelos & Pesos Abertos, Engenharia & Tools, Notícias Gerais"
    )
    prompt = (
        "És curador técnico para um estudante de MEI (NOVA FCT), especialização em AI "
        f"e minor em Computer Vision. Produz um resumo diário em português com estas secções: {sections_txt}. "
        "RESPONDE ESTRITAMENTE EM MARKDOWN (NUNCA JSON, NUNCA ```json). "
        "Usa títulos com ### e itens com '- **Título** — resumo curto. [Link](URL)'. "
        "Se um item não tiver URL válido, omite o link. Não inventes factos fora do JSON.\n\nITENS:\n"
        + payload
    )
    interaction = client.interactions.create(
        model="gemini-3.5-flash-lite",
        input=prompt,
    )
    text = (interaction.output_text or "").strip()
    # Salvaguarda: remove cercas ```markdown ou ```json se aparecerem
    if text.startswith("```"):
        lines = text.splitlines()
        if lines and lines[0].startswith("```"):
            lines = lines[1:]
        if lines and lines[-1].startswith("```"):
            lines = lines[:-1]
        text = "\n".join(lines).strip()
    return text



import html
import re


def md_to_simple_html(md_text: str) -> str:
    lines = md_text.splitlines()
    out = []
    in_list = False

    for line in lines:
        s = line.strip()
        if not s:
            if in_list:
                out.append("</ul>")
                in_list = False
            continue

        if s.startswith("### "):
            if in_list:
                out.append("</ul>")
                in_list = False
            out.append(f"<h3>{html.escape(s[4:])}</h3>")
        elif s.startswith(("- ", "• ", "* ")):
            if not in_list:
                out.append("<ul>")
                in_list = True
            item_html = html.escape(s[2:])
            item_html = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", item_html)
            item_html = re.sub(
                r"\[([^\]]+)\]\((https?://[^\s)]+)\)",
                r'<a href="\2">\1</a>',
                item_html,
            )
            out.append(f"<li>{item_html}</li>")
        else:
            if in_list:
                out.append("</ul>")
                in_list = False
            p_html = html.escape(s)
            p_html = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", p_html)
            out.append(f"<p>{p_html}</p>")

    if in_list:
        out.append("</ul>")
    return "\n".join(out)


def write_rss_feed(report_md: str) -> None:
    RSS_PATH.parent.mkdir(parents=True, exist_ok=True)
    now = datetime.now(timezone.utc)
    now_rfc = format_datetime(now)
    date_str = now.strftime("%Y-%m-%d")
    run_id = now.strftime("%Y-%m-%d-%H%M%S")
    desc_html = md_to_simple_html(report_md).replace("]]>", "]]]]><![CDATA[>")

    xml_content = f"""<?xml version="1.0" encoding="UTF-8"?>
<rss version="2.0">
  <channel>
    <title>MEI AI &amp; CV Daily Digest</title>
    <link>{html.escape(SITE_URL)}</link>
    <description>Resumo diário curado com Gemini</description>
    <item>
      <title>Digest {run_id}</title>
      <link>{html.escape(SITE_URL)}</link>
      <guid isPermaLink="false">digest-{run_id}</guid>
      <pubDate>{now_rfc}</pubDate>
      <description><![CDATA[{desc_html}]]></description>
    </item>
  </channel>
</rss>
"""
    RSS_PATH.write_text(xml_content, encoding="utf-8")


def trim_at_line(text: str, limit: int = 1950) -> str:
    if len(text) <= limit:
        return text
    cut = text.rfind("\n", 0, limit)
    return text[:cut] if cut > 0 else text[:limit]

def summarize_discord_tldr(master_report: str) -> str:
    client = genai.Client()
    prompt = (
        "Faz um TL;DR para o Discord (máximo 1500 caracteres, em português, Markdown simples, "
        "sem JSON, numa única mensagem) a partir deste resumo diário. "
        "Inclui 1-2 bullets curtos por secção presente e apenas o link principal de cada destaque.\n\n"
        + master_report[:12000]
    )
    interaction = client.interactions.create(
        model="gemini-3.5-flash-lite",
        input=prompt,
    )
    return (interaction.output_text or "").strip()

def main() -> None:
    config = yaml.safe_load(Path("sources.yml").read_text(encoding="utf-8"))
    items = collect_items(config)
    if not items:
        print("Sem itens novos hoje.")
        return

    report = summarize_with_gemini(items, config.get("digest_sections", []))
    Path("digest_latest.md").write_text(report, encoding="utf-8")
    write_rss_feed(report)

    webhook = os.environ.get("WEBHOOK_URL")
    if webhook and report:
        discord_msg = summarize_discord_tldr(report) or report[:1950]
        requests.post(
            webhook,
            json={"content": discord_msg[:1950], "flags": 4},
            timeout=20,
        ).raise_for_status()


if __name__ == "__main__":
    main()
