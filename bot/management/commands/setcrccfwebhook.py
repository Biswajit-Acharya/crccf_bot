from asgiref.sync import async_to_sync
from django.conf import settings
from django.core.management.base import BaseCommand, CommandError
from telegram import Bot


class Command(BaseCommand):
    help = "Register the Telegram webhook for Cr Cyber Crime Foundation."

    def handle(self, *args, **options):
        if not settings.TELEGRAM_BOT_TOKEN:
            raise CommandError("TELEGRAM_BOT_TOKEN is not set.")
        if not settings.TELEGRAM_WEBHOOK_URL:
            raise CommandError("TELEGRAM_WEBHOOK_URL is not set.")

        bot = Bot(token=settings.TELEGRAM_BOT_TOKEN)
        webhook_url = settings.TELEGRAM_WEBHOOK_URL.rstrip("/") + "/" + settings.TELEGRAM_WEBHOOK_PATH
        success = async_to_sync(bot.set_webhook)(url=webhook_url)
        if not success:
            raise CommandError("Telegram rejected the webhook registration.")

        self.stdout.write(self.style.SUCCESS(f"Webhook registered: {webhook_url}"))
