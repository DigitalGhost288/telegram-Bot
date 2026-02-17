import telebot
from telebot import types
import random
import os
import string

TOKEN = "YOUR_TOKEN_HERE"
bot = telebot.TeleBot('TOKEN')

# ===== Приветствия =====
hello_messages = [
    "Здравствуй! Готов начать работу?",
    "Добро пожаловать! Что будем делать?",
    "Привет! Рад тебя видеть 😊",
    "👋 Привет! Я твой помощник. Чем могу помочь сегодня?",
    "Привет! Надеюсь, у тебя отличное настроение!"
]

# ===== КНОПКИ =====
def main_keyboard():
    markup = types.ReplyKeyboardMarkup(resize_keyboard=True)
    markup.add("/pass_word", "/mem")
    markup.add("/heh 5", "/bye")
    return markup

# ===== START =====
@bot.message_handler(commands=['start'])
def send_hello(message):
    bot.send_message(
        message.chat.id,
        random.choice(hello_messages),
        reply_markup=main_keyboard()
    )

# ===== PASS GENERATOR =====
@bot.message_handler(commands=['pass_word'])
def gen_pass(message):
    length = 10
    elements = string.ascii_letters + string.digits + "_*@"
    password = ''.join(random.choice(elements) for _ in range(length))
    bot.reply_to(message, f"🔐 Твой пароль:\n{password}")

# ===== HEH =====
@bot.message_handler(commands=['heh'])
def send_heh(message):
    try:
        parts = message.text.split()
        count = int(parts[1]) if len(parts) > 1 else 5
        
        if count > 1000:
            bot.reply_to(message, "⚠ Лимит 1000!")
            return
        
        bot.reply_to(message, "he" * count)
    
    except ValueError:
        bot.reply_to(message, "❌ Нужно указать число!")

# ===== MEM =====
@bot.message_handler(commands=['mem'])
def send_mem(message):
        names_files = os.listdir('image')
        file_name = random.choice(names_files)
        with open(f'image/{file_name}', 'rb') as f:
            bot.send_photo(message.chat.id, f)

# ===== HELP =====
@bot.message_handler(commands=['help'])
def send_help(message):
    bot.reply_to(message, """
📌 Команды:
/start - запуск
/bye - выход
/pass_word - генератор пароля
/heh число - повторяет "he"
/mem - случайный мем
""")

# ===== BYE =====
@bot.message_handler(commands=['bye'])
def send_bye(message):
    bot.reply_to(message, "Пока! Удачи!")

# ===== ECHO =====
@bot.message_handler(func=lambda message: True)
def echo_all(message):
    bot.reply_to(message, f"Ты написал: {message.text}")

# ===== ЗАПУСК =====
bot.infinity_polling()