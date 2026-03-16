# Gmail AI Summarizer Bot

Bot tự động theo dõi Gmail inbox, tóm tắt email mới bằng OpenAI và gửi kết quả qua Telegram.

## Features

- Theo dõi email mới trong Gmail
- Tóm tắt nội dung bằng OpenAI
- Gửi summary sang Telegram
- Chạy realtime (check inbox mỗi 15 giây)
- Không lưu API key trong code (dùng `.env`)

---

# Architecture

Gmail → Python Bot → OpenAI → Telegram
New Email
   ↓
Gmail API
   ↓
Extract email body
   ↓
OpenAI summarize
   ↓
Send Telegram notification

repo/
│
├── src/
│   ├── main.py
│   └── config.py
│
├── data/
├── models/
├── notebooks/
├── scripts/
│
├── requirements.txt
├── environment.yml
├── .env.example
├── .gitignore
└── README.md

Requirements

Python 3.10

Conda

Gmail API enabled

Telegram Bot

OpenAI API Key

Setup
1. Clone repository
git clone <repo-url>
cd <repo-name>
2. Create environment
conda env create -f environment.yml
conda activate ai-bot
3. Create environment variables

Copy example:

cp .env.example .env

Edit .env:

OPENAI_API_KEY=

TELEGRAM_BOT_TOKEN=
TELEGRAM_CHAT_ID=

GMAIL_CREDENTIALS_PATH=credentials.json
Gmail API Setup

Go to Google Cloud Console

Enable Gmail API

Create OAuth Client ID

Download credentials file

Rename to:

credentials.json

Place it in the project root.

Telegram Bot Setup

Create a bot using:

@BotFather

Get:

TELEGRAM_BOT_TOKEN

Get your chat ID:

https://api.telegram.org/bot<TOKEN>/getUpdates
Run the Bot
python src/main.py

First run will open a browser for Gmail authentication.

A token.pkl file will be generated for future logins.

Run in Background (Server)

Example using nohup:

nohup python src/main.py > bot.log 2>&1 &

Check logs:

tail -f bot.log
Example Telegram Output
📧 New Email

From: Amazon

Subject: Your order shipped

🤖 Summary

• Order has been shipped
• Delivery expected Friday
• Tracking link included
Security

Never commit sensitive files:

.env
credentials.json
token.pkl

They are excluded via .gitignore.

Possible Improvements

Gmail realtime push notifications

Email classification (AI)

Auto-reply suggestions

Telegram interactive buttons

Vector search over inbox

License

MIT
```
nohup python src/main.py > bot.log 2>&1 &
ps aux | grep main.py
tail -f bot.log