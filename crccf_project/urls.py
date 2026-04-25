from django.contrib import admin
from django.urls import path

from django.conf import settings

from bot.views import home, telegram_webhook

urlpatterns = [
    path("admin/", admin.site.urls),
    path("", home, name="home"),
    path(settings.TELEGRAM_WEBHOOK_PATH, telegram_webhook, name="telegram-webhook"),
]
