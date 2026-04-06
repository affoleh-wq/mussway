import telebot
from telebot.types import InlineKeyboardMarkup, InlineKeyboardButton, WebAppInfo
from flask import Flask, request, jsonify
import threading
import os

TOKEN = os.environ.get("TOKEN",
                        "8758907015:AAGLt8fnehkYDK6TVBXqmwWr260MRBR5PgI")
APP_URL = os.environ.get("APP_URL", "https://fit-coach-ai-rus.lovable.app/app")

bot = telebot.TeleBot(TOKEN)
app = Flask(__name__)

users = {}

@bot.message_handler(commands=['start'])
def start(message):
    keyboard = InlineKeyboardMarkup()
    keyboard.add(
        InlineKeyboardButton(
            text="🏋️ Открыть FitCoach AI",
            web_app=WebAppInfo(url=APP_URL)
        )
    )
    bot.send_message(
        message.chat.id,
        f"👋 Привет, {message.from_user.first_name}! Открой приложение:",
        reply_markup=keyboard
    )

@app.route('/api/user', methods=['POST'])
def save_user():
    data = request.json
    user_id = data.get('user_id')
    users[user_id] = data
    print(f"Пользователь: {data}")
    return jsonify({"status": "ok"})

@app.route('/')
def index():
    return "Bot is running!", 200

threading.Thread(target=lambda: bot.polling(none_stop=True)).start()

if __name__ == '__main__':
    port = int(os.environ.get("PORT", 5000))
    app.run(host='0.0.0.0', port=port)