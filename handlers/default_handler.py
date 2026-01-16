"""
Обработчик сообщений по умолчанию
"""
from telebot import types
from utils.messages import UNKNOWN_MESSAGE
from utils.logger import setup_logger

logger = setup_logger(__name__)

def handle_default(bot, message: types.Message):
    """
    Обработка сообщений, которые не подходят под другие обработчики
    """
    try:
        logger.info(f"Неизвестное сообщение от пользователя {message.from_user.id}: {message.text}")
        bot.send_message(message.chat.id, UNKNOWN_MESSAGE)
    except Exception as e:
        logger.error(f"Ошибка в handle_default: {e}", exc_info=True)
        bot.send_message(
            message.chat.id,
            "Извините, произошла ошибка. Попробуйте позже."
        )
