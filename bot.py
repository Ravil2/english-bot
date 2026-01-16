"""
Главный файл бота
"""
import telebot
from telebot import types
from config import BOT_TOKEN, BOT_NAME
from utils.logger import setup_logger
from handlers.start_handler import handle_start
from handlers.help_handler import handle_help
from handlers.default_handler import handle_default

# Настройка логирования
logger = setup_logger(__name__)

# Инициализация бота
bot = telebot.TeleBot(BOT_TOKEN)

# Хранилище данных пользователей (в продакшене лучше использовать БД)
user_data = {}

@bot.message_handler(commands=['start'])
def start_command(message: types.Message):
    """Обработка команды /start"""
    handle_start(bot, message, user_data)

@bot.message_handler(commands=['help'])
def help_command(message: types.Message):
    """Обработка команды /help"""
    handle_help(bot, message)

@bot.message_handler(func=lambda message: True)
def default_message(message: types.Message):
    """Обработка всех остальных сообщений"""
    handle_default(bot, message)

def main():
    """Главная функция запуска бота"""
    try:
        logger.info(f"Запуск бота {BOT_NAME}...")
        logger.info("Бот успешно запущен и готов к работе")
        bot.infinity_polling(none_stop=True, interval=0, timeout=20)
    except KeyboardInterrupt:
        logger.info("Бот остановлен пользователем")
    except Exception as e:
        logger.error(f"Критическая ошибка: {e}", exc_info=True)
        raise

if __name__ == '__main__':
    main()
