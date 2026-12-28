# AI Sentiment News Tracker: News Mood, Honest Limits

A small Python sketch that reads one RSS feed, drops links already in a local JSON cache, asks a language model to score each headline and summary from 1 highly bearish to 10 highly bullish with a rationale and entities, and can fire a webhook alert on extreme scores.

Write-up with honest limits: https://muhammadrauf.com/ai-sentiment-news-tracker-news-mood/

## Honest scope

- Credit: temperature 0.1, JSON mode, duplicate cache idea, webhook timeout five seconds, status checked, clean feed reader, analyser and notifier split.
- Remembered before it was read. Links are cached at fetch time, before keyword filtering and before analysis, verified: a filtered article never returns when the keyword widens, and a crash loses the whole batch permanently. Identity is the raw link string, tracking variants are new articles, updated stories at the same link are ignored forever, entry identifier never read. Corrupt cache silently empty verified, no expiry, cap or locking, cache path fixed to current folder.
- A summary is not the story. Article page never opened, feed title and summary only, paywall subscribe text sent to the model verified. Published time read then unused, old items alert as breaking, source and author discarded, syndicated duplicates scored repeatedly. Keyword is a raw substring, the letters a and i matched the word said verified, one keyword, one feed, one manual run, no polling loop or schedule despite the continuous claim. Feed error flag and HTTP status never checked, error status entries still used verified, dead feed prints no new articles.
- Neutral is also the error message. Reply never validated: score 999 with mass mention rationale and entity word joined letter by letter printed and sent to webhook verified. String score crashes threshold comparison verified, numeric entity crashes print verified, both after caching. Missing key, provider failure and bad JSON all return neutral score 5 verified, indistinguishable from calm news, no failure count or nonzero exit, rerun after fixing the key finds nothing. Headline text unfenced in the prompt verified.
- The alert only one chat app can read. Payload has a Discord style content field only, Slack text field absent, title and rationale mentions and markdown pass through raw verified, failed alert only printed, no retry or record. Thresholds hardcoded 3 and 8, no cooldown or digest, nothing stored, no history, trend or daily digest despite the plan. Usage text names a module command that fails, verified, correct module is the analyser. README and licence were empty, MIT added. One test covers cache file handling only.

## Installation

```bash
git clone https://github.com/muhammadrauf786/AI-Sentiment-News-Tracker.git
cd AI-Sentiment-News-Tracker
pip install -r requirements.txt
# Create a .env file with OPENAI_API_KEY and optionally SENTIMENT_WEBHOOK_URL, then:
python -m src.sentiment_analyzer https://news.google.com/rss "Tesla"
```

## Testing

Checked 28 December 2026. All five Python files compile. Behaviour verified by direct execution with stubbed dependencies, covering caching before filtering, tracking variants, feed error ignored, corrupt cache, keyword substring, paywall summary, neutral failure score, score 999 webhook, string score and numeric entity crashes, Discord only payload, documented command failing. Existing test suite not run, pytest and runtime libraries not installed. No live feed, model call or webhook made.

## Build order

1. Cache outcomes not sightings, failed and filtered items retryable, canonical identity.
2. Full text or labelled summary evidence, paywall excluded, age and source shown.
3. Ticker aliases, word boundary keywords, several feeds and keywords, duplicates collapsed.
4. Validate replies, integer score 1 to 10, entities found in text, loud failures.
5. Failure visible, missing key stops early, neutral only for neutral news.
6. Correct payload per chat app, mentions neutralised, retry, cooldown, digest.
7. Store score history with time and source, trend and daily digest.
8. Offline stubbed tests for widened keyword, string score, 999, dead feed, paywall.

## Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md). Keep evidence, failure visibility and honest limits explicit in any change.

## License

MIT, see [LICENSE](LICENSE).
