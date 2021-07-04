"""
Day 033 - AI Sentiment News Tracker
src/sentiment_analyzer.py

Leverages OpenAI to score sentiment and analyze financial news updates.
Also handles sys.argv execution commands.
"""

import os
import sys
import json
from pathlib import Path
import openai
from dotenv import load_dotenv

from .feed_reader import fetch_new_articles
from .notifier import send_webhook_alert

load_dotenv()

def analyze_article(title: str, summary: str) -> dict:
    """Uses OpenAI to extract entities, assign sentiment score (1-10), and summarize."""
    key = os.getenv("OPENAI_API_KEY")
    if not key:
        return {"sentiment_score": 5, "rationale": "API key missing", "entities": []}
        
    client = openai.OpenAI(api_key=key)
    
    system_prompt = (
        "You are a FinTech Sentiment Analyzer. Read the title and summary of this news article.\n"
        "Assign a numeric sentiment score (1 to 10, where 1 is highly bearish, 10 is highly bullish, 5 is neutral).\n"
        "Provide a one-sentence rationale of the market impact, and list companies or figures mentioned.\n"
        "Return a JSON object containing exactly these keys:\n"
        "  'sentiment_score': integer (1-10)\n"
        "  'rationale': string\n"
        "  'entities': array of strings"
    )
    
    user_prompt = f"TITLE: {title}\nSUMMARY: {summary}"
    
    try:
        response = client.chat.completions.create(
            model="gpt-4o-mini",
            messages=[
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": user_prompt}
            ],
            temperature=0.1,
            response_format={"type": "json_object"}
        )
        return json.loads(response.choices[0].message.content.strip())
    except Exception as e:
        print(f"⚠️ OpenAI analysis failed: {e}")
        return {"sentiment_score": 5, "rationale": "Extraction failed", "entities": []}

def main():
    if len(sys.argv) < 2:
        print("Usage: python -m src <rss_feed_url> [keyword_to_filter]")
        print("Example: python -m src https://news.google.com/rss \"Tesla\"")
        sys.exit(1)
        
    feed_url = sys.argv[1]
    keyword = sys.argv[2].lower() if len(sys.argv) > 2 else ""
    
    cache_dir = Path(".")
    articles = fetch_new_articles(feed_url, cache_dir)
    
    if not articles:
        print("No new articles since last check.")
        return
        
    print(f"Found {len(articles)} new articles. Filtering and analyzing...")
    
    for art in articles:
        title = art["title"]
        summary = art["summary"]
        
        # Keyword filter
        if keyword and keyword not in title.lower() and keyword not in summary.lower():
            continue
            
        print(f"\n📰 Title: {title}")
        print("🧠 Analyzing sentiment...")
        analysis = analyze_article(title, summary)
        
        score = analysis.get("sentiment_score", 5)
        rationale = analysis.get("rationale", "")
        entities = analysis.get("entities", [])
        
        print(f"   Score: {score}/10 | Entities: {', '.join(entities)}")
        print(f"   Impact: {rationale}")
        
        # Webhook threshold alert (High bullish/bearish scores: <= 3 or >= 8)
        webhook_url = os.getenv("SENTIMENT_WEBHOOK_URL")
        if webhook_url and (score <= 3 or score >= 8):
            print("🚀 Sending webhook alert for high-impact news...")
            send_webhook_alert(webhook_url, title, art["link"], score, rationale)

if __name__ == "__main__":
    main()
