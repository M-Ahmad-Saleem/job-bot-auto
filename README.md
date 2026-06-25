# Job Search Bot - Setup Guide

## Step 1: Telegram Bot Banao (2 minute)

1. Telegram mein @BotFather open karo
2. /newbot type karo, naam do
3. Token copy karo

4. @userinfobot ko message karo
5. Chat ID copy karo

## Step 2: job_bot.py update karo (local use ke liye)

TELEGRAM_BOT_TOKEN = "1234567890:ABC-xyz"
TELEGRAM_CHAT_ID   = "987654321"

## Step 3A: GitHub Actions (free, automatic)

1. GitHub par naya repo banao
2. Yeh saari files upload karo
3. Settings > Secrets > Actions mein daalo:
   - TELEGRAM_BOT_TOKEN
   - TELEGRAM_CHAT_ID
4. Actions tab mein "Job Search Bot" enable karo

Har 30 minute mein automatic check hoga. Bilkul free.

## Step 3B: Local PC par run karo

pip install -r requirements.txt
python job_bot.py

## Notification Format

New Job Alert!
Senior UI/UX Designer
Company: Acme Corp
Source: Indeed

[View Job] -> link
