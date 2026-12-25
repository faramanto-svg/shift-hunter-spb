import os
from contextlib import asynccontextmanager

from fastapi import FastAPI, Request, HTTPException
from telegram import Update, ReplyKeyboardMarkup
from telegram.ext import (
    Application,
    CommandHandler,
    MessageHandler,
    ContextTypes,
    filters
)

TOKEN = os.getenv("BOT_TOKEN")
URL = os.getenv("RENDER_EXTERNAL_URL")
from database import init_db
if not TOKEN or not URL:
    raise RuntimeError("Не настроены BOT_TOKEN или RENDER_EXTERNAL_URL")

bot = Application.builder().token(TOKEN).build()


async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    keyboard = [
        ["🔥 Выгодные смены", "🏆 ТОП-20"],
        ["🆕 Новые смены", "📍 Районы"],
        ["💰 Настройки оплаты", "⭐ Избранное"]
    ]

    markup = ReplyKeyboardMarkup(
        keyboard,
        resize_keyboard=True
    )

    await update.message.reply_text(
        "🤖 SHIFT HUNTER SPB\n\n"
        "Добро пожаловать!\n"
        "Поиск выгодных подработок Санкт-Петербурга.\n\n"
        "Выбери нужный раздел:",
        reply_markup=markup
    )


async def menu(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "Раздел находится в разработке. Скоро здесь появятся смены!"
    )


bot.add_handler(CommandHandler("start", start))
bot.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, menu))


@asynccontextmanager
async def lifespan(app: FastAPI):
    await init_db()
    await bot.initialize()
    await bot.start()

    await bot.bot.set_webhook(
        url=f"{URL}/telegram"
    )

    yield

    await bot.bot.delete_webhook()
    await bot.stop()
    await bot.shutdown()


app = FastAPI(lifespan=lifespan)


@app.get("/")
async def home():
    return {"status": "SHIFT HUNTER SPB online"}


@app.post("/telegram")
async def telegram_webhook(request: Request):
    data = await request.json()

    update = Update.de_json(data, bot.bot)

    await bot.process_update(update)

    return {"ok": True}
