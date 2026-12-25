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
        "Para cada item relevante, resume em 1-2 linhas o que mudou e porque importa, mantendo o link original. "
        "Não inventes factos fora do JSON.\n\nITENS:\n" + payload
    )
    interaction = client.interactions.create(
        model="gemini-3.5-flash-lite",
        input=prompt,
    )
    return (interaction.output_text or "").strip()


def write_rss_feed(report_md: str) -> None:
    RSS_PATH.parent.mkdir(parents=True, exist_ok=True)
    now = datetime.now(timezone.utc)
    now_rfc = format_datetime(now)
    date_str = now.strftime("%Y-%m-%d")

    rss = ET.Element("rss", version="2.0")
    channel = ET.SubElement(rss, "channel")
    ET.SubElement(channel, "title").text = "MEI AI & CV Daily Digest"
    ET.SubElement(channel, "link").text = SITE_URL
    ET.SubElement(channel, "description").text = "Resumo diário curado com Gemini"

    item = ET.SubElement(channel, "item")
    ET.SubElement(item, "title").text = f"Digest {date_str}"
    ET.SubElement(item, "link").text = SITE_URL
    ET.SubElement(item, "guid", isPermaLink="false").text = f"digest-{date_str}"
    ET.SubElement(item, "pubDate").text = now_rfc
    ET.SubElement(item, "description").text = report_md

    ET.ElementTree(rss).write(RSS_PATH, encoding="utf-8", xml_declaration=True)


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
    if webhook:
        requests.post(webhook, json={"content": report[:1900]}, timeout=20).raise_for_status()


if __name__ == "__main__":
    main()
