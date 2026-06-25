import feedparser
import requests
import json
import os
import time
import sys
import schedule
from datetime import datetime

TELEGRAM_BOT_TOKEN = os.environ.get("TELEGRAM_BOT_TOKEN", "YOUR_BOT_TOKEN_HERE")
TELEGRAM_CHAT_ID   = os.environ.get("TELEGRAM_CHAT_ID",   "YOUR_CHAT_ID_HERE")
SEEN_JOBS_FILE     = "seen_jobs.json"

CV_KEYWORDS = [
    "ui/ux", "ui ux", "product designer", "ux designer", "ui designer",
    "figma", "design system", "user experience", "interaction design",
    "senior designer", "lead designer", "remote designer"
]

RSS_FEEDS = [
    "https://rss.indeed.com/rss?q=UI+UX+Designer&l=Remote&sort=date",
    "https://weworkremotely.com/remote-jobs/search.rss?term=ux+designer",
    "https://remoteok.com/remote-ux-designer-jobs.rss",
    "https://www.rozee.pk/rss/jobs?q=ui+ux+designer",
]

def load_seen_jobs():
    if os.path.exists(SEEN_JOBS_FILE):
        with open(SEEN_JOBS_FILE, "r") as f:
            return set(json.load(f))
    return set()

def save_seen_jobs(seen):
    with open(SEEN_JOBS_FILE, "w") as f:
        json.dump(list(seen), f)

def is_relevant(title, summary=""):
    text = (title + " " + summary).lower()
    return any(kw in text for kw in CV_KEYWORDS)

def send_telegram(message):
    url = f"https://api.telegram.org/bot{TELEGRAM_BOT_TOKEN}/sendMessage"
    payload = {
        "chat_id": TELEGRAM_CHAT_ID,
        "text": message,
        "parse_mode": "Markdown",
        "disable_web_page_preview": False
    }
    try:
        r = requests.post(url, json=payload, timeout=10)
        r.raise_for_status()
        return True
    except Exception as e:
        print(f"Telegram error: {e}")
        return False

def check_jobs():
    seen = load_seen_jobs()
    new_count = 0

    for feed_url in RSS_FEEDS:
        try:
            feed = feedparser.parse(feed_url)
            source = feed.feed.get("title", feed_url.split("/")[2])
            print(f"Checking: {source} ({len(feed.entries)} entries)")

            for entry in feed.entries:
                job_id  = entry.get("id") or entry.get("link", "")
                title   = entry.get("title", "No title")
                link    = entry.get("link", "")
                summary = entry.get("summary", "")

                if job_id in seen:
                    continue

                if not is_relevant(title, summary):
                    seen.add(job_id)
                    continue

                company = entry.get("author", "")
                if not company:
                    company = "Unknown Company"

                msg = f"*New Job Alert!*\n\n*{title}*\nCompany: {company}\nSource: {source}\n\n[View Job]({link})"

                if send_telegram(msg):
                    print(f"  Sent: {title}")
                    new_count += 1

                seen.add(job_id)
                time.sleep(1)

        except Exception as e:
            print(f"Feed error: {e}")

    save_seen_jobs(seen)
    print(f"[{datetime.now().strftime('%H:%M:%S')}] Done. New jobs: {new_count}")

def main():
    if "--once" in sys.argv:
        check_jobs()
        return

    print("Job Bot started!")
    send_telegram("Job bot started! Monitoring Indeed, Rozee.pk, Remote OK...")
    check_jobs()
    schedule.every(30).minutes.do(check_jobs)

    while True:
        schedule.run_pending()
        time.sleep(60)

if __name__ == "__main__":
    main()
