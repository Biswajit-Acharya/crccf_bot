from django.core.management.base import BaseCommand, CommandError

from bot.services.telegram_bot import build_application


class Command(BaseCommand):
    help = "Run the Cr Cyber Crime Foundation Telegram bot in polling mode."

    def handle(self, *args, **options):
        try:
            application = build_application()
        except ValueError as exc:
            raise CommandError(str(exc)) from exc

        self.stdout.write(self.style.SUCCESS("Starting Cr Cyber Crime Foundation Telegram bot in polling mode..."))
        application.run_polling()
