"""
Day 033 - AI Sentiment News Tracker
src/notifier.py

Handles sending webhook notifications to Discord/Slack.
"""

import requests

def send_webhook_alert(webhook_url: str, title: str, link: str, score: int, rationale: str):
    """Sends a formatted POST request to the configured Slack or Discord webhook."""
    payload = {
        "content": f"🚨 **High Impact Market News Detected** 🚨\n"
                   f"**Title:** {title}\n"
                   f"**Link:** {link}\n"
                   f"**Sentiment Score:** {score}/10\n"
                   f"**Rationale:** {rationale}"
    }
    
    try:
        response = requests.post(webhook_url, json=payload, timeout=5)
        if response.status_code not in (200, 204):
            print(f"⚠️ Webhook returned status code {response.status_code}")
    except Exception as e:
        print(f"⚠️ Failed to send webhook alert: {e}")
