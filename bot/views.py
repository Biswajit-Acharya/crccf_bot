import json

from django.conf import settings
from django.http import HttpRequest, HttpResponseBadRequest, JsonResponse
from django.shortcuts import render
from django.views.decorators.csrf import csrf_exempt
from django.views.decorators.http import require_POST

from bot.services.telegram_bot import process_telegram_update


def home(request: HttpRequest):
    return render(
        request,
        "bot/home.html",
        {
            "bot_name": settings.TELEGRAM_BOT_NAME,
            "bot_username": settings.TELEGRAM_BOT_USERNAME,
            "button_label": settings.TELEGRAM_START_BUTTON_LABEL,
            "welcome_message": settings.TELEGRAM_WELCOME_TEMPLATE.format(user_name="user name"),
            "webhook_path": settings.TELEGRAM_WEBHOOK_PATH,
        },
    )


@csrf_exempt
@require_POST
def telegram_webhook(request: HttpRequest):
    try:
        payload = json.loads(request.body.decode("utf-8"))
    except (json.JSONDecodeError, UnicodeDecodeError):
        return HttpResponseBadRequest("Invalid JSON payload.")

    process_telegram_update(payload)
    return JsonResponse({"ok": True})
