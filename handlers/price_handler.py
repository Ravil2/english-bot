"""
Обработчик показа цен
"""
from telebot import types
from utils.messages import PRICES_MESSAGE
from utils.keyboards import create_price_keyboard
from utils.logger import setup_logger

logger = setup_logger(__name__)

def show_prices(bot, message: types.Message, user_data: dict):
    """
    Показывает цены на курсы
    """
    try:
        logger.info(f"Пользователь {message.from_user.id} запросил цены")
        
        bot.send_message(message.chat.id, PRICES_MESSAGE)
        
        markup = create_price_keyboard()
        bot.send_message(message.chat.id, "Что хотите сделать?", reply_markup=markup)
        
        from handlers.start_handler import handle_action
        bot.register_next_step_handler(message, lambda m: handle_action(bot, m, user_data))
        
    except Exception as e:
        logger.error(f"Ошибка в show_prices: {e}", exc_info=True)
        bot.send_message(
            message.chat.id,
            "Извините, произошла ошибка. Попробуйте позже."
        )
