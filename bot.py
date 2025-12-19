from telegram import Update
from telegram.ext import ApplicationBuilder, MessageHandler, filters, ContextTypes
import sqlite3
from config import BOT_TOKEN
from ai import ask_ai

async def handle_message(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user_text = update.message.text
    user_id = update.message.from_user.id

    answer = ask_ai(user_text)

    conn = sqlite3.connect("database.db")
    cursor = conn.cursor()

    cursor.execute("INSERT OR IGNORE INTO users (telegram_id) VALUES (?)", (user_id,))
    cursor.execute("""
        INSERT INTO questions (user_id, question, answer)
        VALUES (?, ?, ?)
    """, (user_id, user_text, answer))

    conn.commit()
    conn.close()

    await update.message.reply_text(answer)

app = ApplicationBuilder().token(BOT_TOKEN).build()
app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle_message))

print("Бот запущен...")
app.run_polling()