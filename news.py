import re
import urllib.request
import xml.etree.ElementTree as ET
from datetime import datetime, timezone

FEEDS = [
    ("CNBC World", "https://www.cnbc.com/id/100727362/device/rss/rss.html"),
    ("Investing.com", "https://www.investing.com/rss/news_25.rss"),
]

def get_headlines(limit=12):
    items = []
    for source, url in FEEDS:
        try:
            req = urllib.request.Request(url, headers={"User-Agent": "GlobalMarketAI/1.0"})
            with urllib.request.urlopen(req, timeout=15) as response:
                root = ET.fromstring(response.read())
            for item in root.findall(".//item")[:6]:
                title = re.sub(r"\s+", " ", (item.findtext("title") or "")).strip()
                if title:
                    items.append({
                        "title": title,
                        "link": (item.findtext("link") or "").strip(),
                        "source": source,
                        "published": (item.findtext("pubDate") or "").strip()
                    })
        except Exception as exc:
            print(f"RSS unavailable ({source}): {exc}")
    seen, unique = set(), []
    for item in items:
        key = item["title"].lower()
        if key not in seen:
            seen.add(key)
            unique.append(item)
    return unique[:limit]

def utc_stamp():
    return datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M UTC")
