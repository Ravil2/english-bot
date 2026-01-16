"""
Конфигурация бота
"""
import os
from dotenv import load_dotenv

# Загружаем переменные окружения
load_dotenv()

# Telegram Bot Configuration
BOT_TOKEN = os.getenv('BOT_TOKEN')
MANAGER_CHAT_ID = int(os.getenv('MANAGER_CHAT_ID', 0))
BOT_NAME = os.getenv('BOT_NAME', 'ravil_english_bot')
LOG_LEVEL = os.getenv('LOG_LEVEL', 'INFO')

# Валидация обязательных переменных
if not BOT_TOKEN:
    raise ValueError("BOT_TOKEN не установлен в переменных окружения")

if not MANAGER_CHAT_ID:
    raise ValueError("MANAGER_CHAT_ID не установлен в переменных окружения")
