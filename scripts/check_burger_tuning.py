#!/usr/bin/env python3
"""
Morning check: did Burger Tuning (sales@burgertuning.com) reply to Andrew's email?
Posts result to the #car-talks Slack channel.

Required environment variables:
  GMAIL_TOKEN_JSON     - JSON string of the Gmail OAuth token (refresh_token, etc.)
  GMAIL_CREDS_JSON     - JSON string of the Gmail OAuth client credentials
  SLACK_BOT_TOKEN      - Slack bot token (xoxb-...)
  SLACK_CHANNEL_ID     - Target channel ID (default: C0B3YCV7P26 = #car-talks)
"""

import base64
import json
import os
import sys
from datetime import datetime, timezone

import requests
from google.auth.transport.requests import Request
from google.oauth2.credentials import Credentials
from googleapiclient.discovery import build

SLACK_CHANNEL_ID = os.environ.get("SLACK_CHANNEL_ID", "C0B3YCV7P26")
BURGER_TUNING_DOMAIN = "burgertuning.com"
BURGER_TUNING_EMAIL = "sales@burgertuning.com"


def get_gmail_service():
    creds_json = os.environ.get("GMAIL_CREDS_JSON")
    token_json = os.environ.get("GMAIL_TOKEN_JSON")
    if not creds_json or not token_json:
        raise RuntimeError("GMAIL_CREDS_JSON and GMAIL_TOKEN_JSON env vars are required")

    creds_data = json.loads(creds_json)
    token_data = json.loads(token_json)

    client_config = creds_data.get("installed") or creds_data.get("web") or creds_data
    creds = Credentials(
        token=token_data.get("token"),
        refresh_token=token_data.get("refresh_token"),
        token_uri=client_config.get("token_uri", "https://oauth2.googleapis.com/token"),
        client_id=client_config.get("client_id"),
        client_secret=client_config.get("client_secret"),
        scopes=["https://www.googleapis.com/auth/gmail.readonly"],
    )
    if creds.expired and creds.refresh_token:
        creds.refresh(Request())

    return build("gmail", "v1", credentials=creds, cache_discovery=False)


def find_burger_tuning_reply(service):
    """Search for any incoming message from Burger Tuning (not SENT by us)."""
    query = f"from:({BURGER_TUNING_EMAIL} OR {BURGER_TUNING_DOMAIN})"
    result = service.users().messages().list(userId="me", q=query, maxResults=10).execute()
    messages = result.get("messages", [])

    replies = []
    for msg_ref in messages:
        msg = (
            service.users()
            .messages()
            .get(userId="me", id=msg_ref["id"], format="full")
            .execute()
        )
        label_ids = msg.get("labelIds", [])
        if "SENT" in label_ids:
            continue  # this is a message we sent, skip

        headers = {h["name"].lower(): h["value"] for h in msg["payload"].get("headers", [])}
        subject = headers.get("subject", "(no subject)")
        sender = headers.get("from", "")
        date_ms = int(msg.get("internalDate", 0))
        date_str = datetime.fromtimestamp(date_ms / 1000, tz=timezone.utc).strftime(
            "%Y-%m-%d %H:%M UTC"
        )
        snippet = msg.get("snippet", "")
        replies.append({"subject": subject, "from": sender, "date": date_str, "snippet": snippet})

    return replies


def send_slack_message(text):
    token = os.environ.get("SLACK_BOT_TOKEN")
    if not token:
        raise RuntimeError("SLACK_BOT_TOKEN env var is required")

    resp = requests.post(
        "https://slack.com/api/chat.postMessage",
        headers={"Authorization": f"Bearer {token}", "Content-Type": "application/json"},
        json={"channel": SLACK_CHANNEL_ID, "text": text},
        timeout=15,
    )
    resp.raise_for_status()
    data = resp.json()
    if not data.get("ok"):
        raise RuntimeError(f"Slack API error: {data.get('error')}")


def main():
    print(f"[{datetime.now()}] Checking Gmail for Burger Tuning reply...")

    try:
        service = get_gmail_service()
        replies = find_burger_tuning_reply(service)
    except Exception as exc:
        print(f"ERROR checking Gmail: {exc}", file=sys.stderr)
        sys.exit(1)

    if replies:
        latest = replies[0]
        lines = [
            f"🍔 *Burger Tuning update:* They replied!",
            f"*From:* {latest['from']}",
            f"*Subject:* {latest['subject']}",
            f"*Date:* {latest['date']}",
            f"*Preview:* {latest['snippet']}",
        ]
        if len(replies) > 1:
            lines.append(f"_(+{len(replies) - 1} more message(s) from them)_")
        message = "\n".join(lines)
    else:
        message = "🍔 *Burger Tuning update:* No reply from them yet as of this morning's check."

    print(f"Sending to Slack: {message}")
    try:
        send_slack_message(message)
    except Exception as exc:
        print(f"ERROR sending Slack message: {exc}", file=sys.stderr)
        sys.exit(1)

    print("Done.")


if __name__ == "__main__":
    main()
