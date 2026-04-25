# Cr Cyber Crime Foundation Telegram Bot

This is a **Django-based Telegram bot** for **Cr Cyber Crime Foundation**.

## Features

- **Homepage** with project branding and startup instructions
- **Branded `/start` flow** with the button **Let's begin your journey with Crccf**
- **Welcome reply**: `Hi "user name" welcome to Crccf 😊`
- **Polling mode** for local development
- **Webhook mode** for deployment

## Required environment variables

```powershell
$env:TELEGRAM_BOT_TOKEN="YOUR_BOT_TOKEN"
$env:TELEGRAM_BOT_USERNAME="YOUR_BOT_USERNAME"
```

## Local development with polling

1. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
2. Apply migrations:
   ```bash
   python manage.py migrate
   ```
3. Run Django:
   ```bash
   python manage.py runserver
   ```
4. Run the bot in polling mode:
   ```bash
   python manage.py runcrccfbot
   ```

## Webhook deployment

Set these variables:

```powershell
$env:TELEGRAM_BOT_TOKEN="YOUR_BOT_TOKEN"
$env:TELEGRAM_BOT_USERNAME="YOUR_BOT_USERNAME"
$env:TELEGRAM_WEBHOOK_SECRET="your-secret-path"
$env:TELEGRAM_WEBHOOK_URL="https://your-domain.com"
```

Then:

1. Start Django on your server
2. Register the webhook:
   ```bash
   python manage.py setcrccfwebhook
   ```
3. Telegram will send updates to:
   ```text
   https://your-domain.com/telegram/webhook/your-secret-path/
   ```
