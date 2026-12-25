import os
import logging
from telegram import Update
from telegram.ext import (
    Application,
    CommandHandler,
    ContextTypes
)

logging.basicConfig(level=logging.INFO)

TOKEN = os.getenv("BOT_TOKEN")


async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    keyboard = [
        ["🔥 Выгодные смены"],
        ["🆕 Новые смены"],
        ["🏆 ТОП-20 смен"],
        ["⚙️ Настройки"]
    ]

    from telegram import ReplyKeyboardMarkup

    markup = ReplyKeyboardMarkup(
        keyboard,
        resize_keyboard=True
    )

    await update.message.reply_text(
        "🤖 SHIFT HUNTER SPB\n\n"
        "Добро пожаловать!\n\n"
        "Я помогу находить самые выгодные "
        "подработки в Санкт-Петербурге.\n\n"
        "Сейчас настраивается система мониторинга.",
        reply_markup=markup
    )


async def help_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "Доступные команды:\n"
        "/start — главное меню\n"
        "/help — помощь\n"
        "/status — состояние бота"
    )


async def status(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "🟢 SHIFT HUNTER SPB работает.\n"
        "Система подключения источников готовится."
    )


def main():
    if not TOKEN:
        raise RuntimeError("Не задан BOT_TOKEN")

    app = Application.builder().token(TOKEN).build()

    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("help", help_command))
    app.add_handler(CommandHandler("status", status))

    app.run_polling()


if __name__ == "__main__":
    main()
