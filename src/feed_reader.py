"""
Day 033 - AI Sentiment News Tracker
src/feed_reader.py

Polls RSS feeds using feedparser and manages a simple JSON cache to prevent duplicate alerts.
"""

import json
from pathlib import Path
import feedparser
from typing import List, Dict

CACHE_FILE = ".news_cache.json"

def load_cache(cache_dir: Path) -> set:
    """Loads previously processed URLs from the cache file."""
    cache_path = cache_dir / CACHE_FILE
    if cache_path.exists():
        try:
            return set(json.loads(cache_path.read_text(encoding="utf-8")))
        except Exception:
            return set()
    return set()

def save_cache(cache_dir: Path, processed_urls: set):
    """Saves processed URLs back to cache file."""
    cache_path = cache_dir / CACHE_FILE
    try:
        cache_path.write_text(json.dumps(list(processed_urls)), encoding="utf-8")
    except Exception as e:
        print(f"⚠️ Failed to write URL cache: {e}")

def fetch_new_articles(feed_url: str, cache_dir: Path) -> List[Dict]:
    """Polls RSS feed and filters out already processed articles."""
    processed = load_cache(cache_dir)
    print(f"📡 Fetching RSS Feed from: {feed_url}...")
    feed = feedparser.parse(feed_url)
    
    new_articles = []
    for entry in feed.entries:
        link = entry.get("link")
        if not link:
            continue
            
        if link not in processed:
            # Parse basic fields
            new_articles.append({
                "title": entry.get("title", ""),
                "summary": entry.get("summary", ""),
                "link": link,
                "published": entry.get("published", "")
            })
            processed.add(link)
            
    # Update cache
    save_cache(cache_dir, processed)
    return new_articles
