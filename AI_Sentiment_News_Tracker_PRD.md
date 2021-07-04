# Product Requirements Document (PRD)

**Project Title:** Day 033 - AI Sentiment News Tracker
**Category:** Python - Autonomous AI Web Scrapers & Agents
**Target Audience:** Day Traders, Financial Analysts, PR Teams.

## 1. Executive Summary & Objective
The "AI Sentiment News Tracker" autonomously monitors RSS feeds or news APIs for specific keywords (e.g., "Apple", "Tesla", "AI Regulation"). When a new article is published, it scrapes the text, uses an LLM to score the sentiment (Bullish, Bearish, Neutral) and summarize the core impact. It outputs a daily digest or sends real-time webhook alerts.

## 2. Core Features & Capabilities
- **RSS Ingestion:** Uses `feedparser` to continuously poll standard news feeds (Reuters, Bloomberg, HackerNews).
- **Sentiment Scoring:** LLM evaluates the article and assigns a 1-10 sentiment score along with a one-sentence rationale.
- **Entity Extraction:** Identifies other companies or key figures mentioned in the article alongside the main target.
- **Discord/Slack Webhooks:** Can push critical "Highly Bearish/Bullish" news immediately to a chat application.

## 3. Technical Specifications & Architecture
- **Language:** Python 3.9+
- **Paradigm:** Daemon/Cron-style continuous polling script.
- **Argument Parsing:** `sys.argv`.
- **Dependencies:** `python-dotenv`, `openai`, `feedparser`, `requests`.

### 3.1 Required Directory Structure
```text
Day_033_AI_Sentiment_News_Tracker/
├── Day_033_AI_Sentiment_News_Tracker_PRD.md
├── README.md
├── requirements.txt
├── .gitignore
├── LICENSE
├── src/
│   ├── __init__.py
│   ├── feed_reader.py
│   ├── sentiment_analyzer.py
│   └── notifier.py
└── tests/
    ├── __init__.py
    └── test_sentiment.py
```

## 4. Organic Git & Anti-Bot Strategy
- **README Style:** "FinTech / Trading" style. Heavily features webhook setup instructions. "White-Hat Educational Disclaimer" included.
- **Commit Strategy (Backdating Script):**
  - **Commit 1:** Message: `Setup sentiment tracker project`.
  - **Commit 2:** Message: `Add feedparser for RSS polling`.
  - **Commit 3:** Message: `Integrate LLM sentiment scoring and Slack webhooks`.

## 5. Security & Edge Cases
- **Duplicate Alerts:** The script must maintain a local SQLite database or JSON cache of previously processed Article URLs to prevent spamming webhooks with the same news on every poll cycle.
- **Paywalls:** Many financial news sites are paywalled. The script must gracefully handle HTTP 403s or generic "Please Subscribe" text blocks, ensuring the LLM doesn't hallucinate sentiment based on a paywall banner.
