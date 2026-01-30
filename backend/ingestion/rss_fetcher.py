import feedparser
from datetime import datetime
from ..utils.text_cleaner import clean_html



PHARMA_FEEDS = {
    "reuters_health": "https://www.reuters.com/rssFeed/healthNews",
    "fiercepharma": "https://www.fiercepharma.com/rss/xml"
}


def fetch_all_feeds():
    events = []

    for source, url in PHARMA_FEEDS.items():
        feed = feedparser.parse(url)

        for entry in feed.entries[:10]:
            events.append({
                "source": source,
                "title": clean_html(entry.get("title", "")),
                "summary": clean_html(entry.get("summary", "")),
                "published": entry.get("published", ""),
                "fetched_at": datetime.utcnow().isoformat()
            })

    return events
