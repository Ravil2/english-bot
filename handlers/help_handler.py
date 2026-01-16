"""
Обработчик команды /help
"""
from telebot import types
from utils.messages import HELP_MESSAGE
from utils.logger import setup_logger

logger = setup_logger(__name__)

def handle_help(bot, message: types.Message):
    """
    Обработка команды /help
    """
    try:
        logger.info(f"Пользователь {message.from_user.id} запросил помощь")
        bot.send_message(message.chat.id, HELP_MESSAGE)
    except Exception as e:
        logger.error(f"Ошибка в handle_help: {e}", exc_info=True)
        bot.send_message(
            message.chat.id,
            "Извините, произошла ошибка. Попробуйте позже."
        )
