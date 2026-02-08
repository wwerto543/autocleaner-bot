import telebot
import time
import os
import logging

# Логи только в консоль
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# Токен из переменных окружения ИЛИ прямо тут
TOKEN = os.getenv("8233913605:AAGvA8kyUWIqdVjNCHyKkglW6vOb4XU_XWc") or "8233913605:AAGvA8kyUWIqdVjNCHyKkglW6vOb4XU_XWc"
bot = telebot.TeleBot(TOKEN)

IS_ACTIVE = True

# 🧹 УДАЛЯЕТ ВХОДЫ
@bot.message_handler(content_types=['new_chat_members'])
def delete_joins(message):
    global IS_ACTIVE
    if IS_ACTIVE:
        time.sleep(0.8)
        try:
            bot.delete_message(message.chat.id, message.message_id)
            logger.info("🧹 Удалён вход")
        except:
            pass

# 🧹 УДАЛЯЕТ ВЫХОДЫ
@bot.message_handler(content_types=['left_chat_member'])
def delete_leaves(message):
    global IS_ACTIVE
    if IS_ACTIVE:
        time.sleep(0.8)
        try:
            bot.delete_message(message.chat.id, message.message_id)
            logger.info("🧹 Удалён выход")
        except:
            pass

# ✅ СТАРТ
@bot.message_handler(commands=['start'])
def cmd_start(message):
    global IS_ACTIVE
    IS_ACTIVE = True
    bot.reply_to(message, "✅ ВКЛЮЧЕН")

# ⏹️ СТОП  
@bot.message_handler(commands=['stop'])
def cmd_stop(message):
    global IS_ACTIVE
    IS_ACTIVE = False
    bot.reply_to(message, "⏹️ ОСТАНОВЛЕН")

# Игнорируем всё остальное
@bot.message_handler(func=lambda m: True)
def ignore_all(message):
    pass

# Запуск
if __name__ == '__main__':
    print("🚀 Бот запущен!")
    bot.infinity_polling()
