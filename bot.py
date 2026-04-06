from telegram import InlineKeyboardButton, InlineKeyboardMarkup, Update, WebAppInfo
from telegram.ext import ApplicationBuilder, CommandHandler, ContextTypes
import os

TOKEN = os.getenv("8711105956:AAFYMR3Peg_dLGKFZsj5exjwRXiXcppNlcU") 

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    keyboard = [
        [
            InlineKeyboardButton(
                text="🚀 Open App",
                web_app=WebAppInfo(url="https://webtoon-uzbek-genius.lovable.app")
            )
        ]
    ]

    await update.message.reply_text(
        "Appni ochish 👇",
        reply_markup=InlineKeyboardMarkup(keyboard)
    )

app = ApplicationBuilder().token(TOKEN).build()
app.add_handler(CommandHandler("start", start))

app.run_polling()
