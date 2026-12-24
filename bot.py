
import os
import threading
from flask import Flask
from telegram import Update
from telegram.ext import (
    Application,
    CommandHandler,
    MessageHandler,
    ContextTypes,
    filters
)

app = Flask(__name__)

@app.route("/")
def home():
    return "VOLUMEEEEE BOT is online! 🤖"

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "🔥 WELCOME TO VOLUMEEEEE BOT!\n\n"
        "Your personal assistant is online.\n"
        "Send me a message!"
    )

async def reply(update: Update, context: ContextTypes.DEFAULT_TYPE):
    message = update.message.text
    await update.message.reply_text(
        f"🤖 VOLUMEEEEE BOT received:\n{message}"
    )

def run_bot():
    token = os.environ.get("BOT_TOKEN")

    if not token:
        print("BOT_TOKEN is missing!")
        return

    bot = Application.builder().token(token).build()

    bot.add_handler(CommandHandler("start", start))
    bot.add_handler(
        MessageHandler(filters.TEXT & ~filters.COMMAND, reply)
    )

    bot.run_polling()

if __name__ == "__main__":
    threading.Thread(target=run_bot, daemon=True).start()
    app.run(
        host="0.0.0.0",
        port=int(os.environ.get("PORT", 10000))
    )
