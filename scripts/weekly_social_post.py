#!/usr/bin/env python3
"""Publish one evergreen portfolio post per ISO week to Mastodon."""
import datetime as dt
import json
import os
import sys
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
QUEUE = ROOT / "social" / "posts.json"


def main() -> int:
    token = os.environ.get("MASTODON_ACCESS_TOKEN", "").strip()
    base = os.environ.get("MASTODON_API_BASE", "https://mastodon.social").rstrip("/")
    if not token:
        print("MASTODON_ACCESS_TOKEN is not configured; no post was published.", file=sys.stderr)
        return 2
    posts = json.loads(QUEUE.read_text(encoding="utf-8"))
    if not posts:
        print("The social post queue is empty.", file=sys.stderr)
        return 2
    iso_year, iso_week, _ = dt.date.today().isocalendar()
    post = posts[((iso_year * 53) + iso_week) % len(posts)]
    status = f"{post['text']}\n\n{post['url']}"
    body = urllib.parse.urlencode({"status": status, "visibility": "public"}).encode()
    request = urllib.request.Request(f"{base}/api/v1/statuses", data=body, headers={
        "Authorization": f"Bearer {token}",
        "Content-Type": "application/x-www-form-urlencoded",
        "Idempotency-Key": f"leonard-portfolio-week-{iso_year}-{iso_week}",
    }, method="POST")
    try:
        with urllib.request.urlopen(request, timeout=30) as response:
            payload = json.loads(response.read().decode("utf-8"))
        print(f"Published: {post['title']} ({payload.get('url', 'status created')})")
        return 0
    except urllib.error.HTTPError as exc:
        detail = exc.read().decode("utf-8", errors="replace")
        print(f"Mastodon API returned HTTP {exc.code}: {detail}", file=sys.stderr)
        return 1
    except urllib.error.URLError as exc:
        print(f"Unable to reach Mastodon: {exc}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
