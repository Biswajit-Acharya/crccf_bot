from asgiref.sync import async_to_sync
from django.conf import settings
from telegram import InlineKeyboardButton, InlineKeyboardMarkup, Update
from telegram.ext import Application, CallbackQueryHandler, CommandHandler, ContextTypes, MessageHandler, filters

from bot.services.legal_support import build_legal_support_response

START_CALLBACK = "crccf_welcome"
LEGAL_SUPPORT_CALLBACK = "crccf_legal_support"
IT_SUPPORT_CALLBACK = "crccf_it_support"
APPLY_JOB_CALLBACK = "crccf_apply_job"
OTHER_OPTIONS_CALLBACK = "crccf_other_options"
REPORT_CRIME_CALLBACK = "crccf_report_crime"
CYBER_TIPS_CALLBACK = "crccf_cyber_tips"

_application = None


def build_start_keyboard() -> InlineKeyboardMarkup:
    return InlineKeyboardMarkup(
        [[InlineKeyboardButton(settings.TELEGRAM_START_BUTTON_LABEL, callback_data=START_CALLBACK)]]
    )


def build_support_keyboard() -> InlineKeyboardMarkup:
    return InlineKeyboardMarkup(
        [
            [
                InlineKeyboardButton(
                    settings.TELEGRAM_LEGAL_SUPPORT_LABEL,
                    callback_data=LEGAL_SUPPORT_CALLBACK,
                ),
                InlineKeyboardButton(
                    settings.TELEGRAM_IT_SUPPORT_LABEL,
                    callback_data=IT_SUPPORT_CALLBACK,
                ),
            ],
            [
                InlineKeyboardButton(
                    settings.TELEGRAM_APPLY_JOB_LABEL,
                    callback_data=APPLY_JOB_CALLBACK,
                ),
                InlineKeyboardButton(
                    settings.TELEGRAM_OTHER_OPTIONS_LABEL,
                    callback_data=OTHER_OPTIONS_CALLBACK,
                ),
            ],
            [
                InlineKeyboardButton(
                    settings.TELEGRAM_REPORT_CRIME_LABEL,
                    callback_data=REPORT_CRIME_CALLBACK,
                ),
                InlineKeyboardButton(
                    settings.TELEGRAM_CYBER_TIPS_LABEL,
                    callback_data=CYBER_TIPS_CALLBACK,
                ),
            ],
        ]
    )


def get_display_name(user) -> str:
    return user.first_name or user.full_name or user.username or "there"


async def start_command(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    message = update.effective_message
    if message is None:
        return

    context.user_data.pop("active_support_flow", None)
    await message.reply_text(
        settings.TELEGRAM_START_MESSAGE,
        reply_markup=build_start_keyboard(),
    )


async def welcome_callback(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    query = update.callback_query
    if query is None or query.message is None:
        return

    context.user_data.pop("active_support_flow", None)
    user_name = get_display_name(query.from_user)
    await query.answer()
    await query.message.reply_text(settings.TELEGRAM_WELCOME_TEMPLATE.format(user_name=user_name))
    await query.message.reply_text(
        settings.TELEGRAM_MENU_PROMPT,
        reply_markup=build_support_keyboard(),
    )


async def legal_support_callback(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    query = update.callback_query
    if query is None or query.message is None:
        return

    context.user_data["active_support_flow"] = "legal_support"
    await query.answer()
    await query.message.reply_text(
        "Legal support selected. Please describe your cyber issue in detail. I will explain the issue in simple language, "
        "tell you what to do next, and list the likely relevant Indian cyber-law sections."
    )


async def it_support_callback(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    query = update.callback_query
    if query is None or query.message is None:
        return

    context.user_data.pop("active_support_flow", None)
    await query.answer()
    await query.message.reply_text(
        "IT support selected. Please describe the technical issue you need help with."
    )


async def apply_job_callback(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    query = update.callback_query
    if query is None or query.message is None:
        return

    context.user_data.pop("active_support_flow", None)
    await query.answer()
    await query.message.reply_text(
        "Apply for job selected. Please send your full name, skills, and CV details."
    )


async def other_options_callback(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    query = update.callback_query
    if query is None or query.message is None:
        return

    context.user_data.pop("active_support_flow", None)
    await query.answer()
    await query.message.reply_text(
        "Other options selected. Please share what cyber crime or software industry support you are looking for."
    )


async def report_crime_callback(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    query = update.callback_query
    if query is None or query.message is None:
        return

    context.user_data.pop("active_support_flow", None)
    await query.answer()
    await query.message.reply_text(
        "To report a cyber crime in India, please visit the National Cyber Crime Reporting Portal at https://cybercrime.gov.in/ or call the helpline number 1930."
    )


async def cyber_tips_callback(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    query = update.callback_query
    if query is None or query.message is None:
        return

    context.user_data.pop("active_support_flow", None)
    await query.answer()
    await query.message.reply_text(
        "Cyber Security Tips:\n1. Never share your OTP or passwords.\n2. Do not click on suspicious links.\n3. Keep your software updated.\n4. Use strong, unique passwords.\n5. Enable Two-Factor Authentication (2FA)."
    )


async def legal_support_message(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    message = update.effective_message
    if message is None or not message.text:
        return

    if context.user_data.get("active_support_flow") != "legal_support":
        return

    await message.reply_text(build_legal_support_response(message.text))


def build_application() -> Application:
    if not settings.TELEGRAM_BOT_TOKEN:
        raise ValueError("TELEGRAM_BOT_TOKEN is not set. Add it to your environment before starting the bot.")

    application = Application.builder().token(settings.TELEGRAM_BOT_TOKEN).build()
    application.add_handler(CommandHandler("start", start_command))
    application.add_handler(CallbackQueryHandler(welcome_callback, pattern=f"^{START_CALLBACK}$"))
    application.add_handler(
        CallbackQueryHandler(legal_support_callback, pattern=f"^{LEGAL_SUPPORT_CALLBACK}$")
    )
    application.add_handler(CallbackQueryHandler(it_support_callback, pattern=f"^{IT_SUPPORT_CALLBACK}$"))
    application.add_handler(CallbackQueryHandler(apply_job_callback, pattern=f"^{APPLY_JOB_CALLBACK}$"))
    application.add_handler(
        CallbackQueryHandler(other_options_callback, pattern=f"^{OTHER_OPTIONS_CALLBACK}$")
    )
    application.add_handler(
        CallbackQueryHandler(report_crime_callback, pattern=f"^{REPORT_CRIME_CALLBACK}$")
    )
    application.add_handler(
        CallbackQueryHandler(cyber_tips_callback, pattern=f"^{CYBER_TIPS_CALLBACK}$")
    )
    application.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, legal_support_message))
    return application


def get_application() -> Application:
    global _application
    if _application is None:
        _application = build_application()
        async_to_sync(_application.initialize)()
    return _application


def process_telegram_update(payload: dict) -> None:
    application = get_application()
    update = Update.de_json(payload, application.bot)
    async_to_sync(application.process_update)(update)
