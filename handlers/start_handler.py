"""
Обработчик команды /start
"""
from telebot import types
from utils.keyboards import create_goal_keyboard
from utils.messages import START_MESSAGE
from utils.logger import setup_logger

logger = setup_logger(__name__)

def handle_start(bot, message: types.Message, user_data: dict):
    """
    Обработка команды /start
    """
    try:
        user_id = message.from_user.id
        user_data[user_id] = {}
        
        logger.info(f"Новый пользователь: {user_id} (@{message.from_user.username})")
        
        bot.send_message(
            message.chat.id,
            START_MESSAGE
        )
        
        markup = create_goal_keyboard()
        bot.send_message(message.chat.id, "Выберите цель:", reply_markup=markup)
        
        bot.register_next_step_handler(message, lambda m: handle_goal(bot, m, user_data))
        
    except Exception as e:
        logger.error(f"Ошибка в handle_start: {e}", exc_info=True)
        bot.send_message(
            message.chat.id,
            "Извините, произошла ошибка. Попробуйте позже."
        )

def handle_goal(bot, message: types.Message, user_data: dict):
    """
    Обработка выбора цели
    """
    try:
        user_id = message.from_user.id
        
        if user_id not in user_data:
            user_data[user_id] = {}
        
        user_data[user_id]['goal'] = message.text
        logger.info(f"Пользователь {user_id} выбрал цель: {message.text}")
        
        from utils.messages import GOAL_SELECTED
        from utils.keyboards import create_level_keyboard
        
        bot.send_message(
            message.chat.id,
            GOAL_SELECTED.format(goal=message.text)
        )
        
        markup = create_level_keyboard()
        bot.send_message(message.chat.id, "Выберите уровень:", reply_markup=markup)
        bot.register_next_step_handler(message, lambda m: handle_level(bot, m, user_data))
        
    except Exception as e:
        logger.error(f"Ошибка в handle_goal: {e}", exc_info=True)
        bot.send_message(
            message.chat.id,
            "Извините, произошла ошибка. Попробуйте позже."
        )

def handle_level(bot, message: types.Message, user_data: dict):
    """
    Обработка выбора уровня
    """
    try:
        user_id = message.from_user.id
        
        if user_id not in user_data:
            user_data[user_id] = {}
        
        user_data[user_id]['level'] = message.text
        logger.info(f"Пользователь {user_id} выбрал уровень: {message.text}")
        
        from utils.messages import LEVEL_SELECTED
        from utils.keyboards import create_action_keyboard
        
        bot.send_message(
            message.chat.id,
            LEVEL_SELECTED
        )
        
        markup = create_action_keyboard()
        bot.send_message(message.chat.id, "Что хотите сделать?", reply_markup=markup)
        bot.register_next_step_handler(message, lambda m: handle_action(bot, m, user_data))
        
    except Exception as e:
        logger.error(f"Ошибка в handle_level: {e}", exc_info=True)
        bot.send_message(
            message.chat.id,
            "Извините, произошла ошибка. Попробуйте позже."
        )

def handle_action(bot, message: types.Message, user_data: dict):
    """
    Обработка действий пользователя
    """
    try:
        user_id = message.from_user.id
        
        if 'Записаться' in message.text:
            from utils.messages import REGISTRATION_REQUEST
            
            bot.send_message(
                message.chat.id,
                REGISTRATION_REQUEST,
                reply_markup=types.ReplyKeyboardRemove()
            )
            bot.register_next_step_handler(message, lambda m: handle_contact(bot, m, user_data))
        
        elif 'вопрос' in message.text.lower():
            from utils.messages import QUESTION_PROMPT
            
            bot.send_message(
                message.chat.id,
                QUESTION_PROMPT,
                reply_markup=types.ReplyKeyboardRemove()
            )
            bot.register_next_step_handler(message, lambda m: handle_question(bot, m, user_data))
        
        elif 'цены' in message.text.lower() or 'Узнать цены' in message.text:
            from handlers.price_handler import show_prices
            show_prices(bot, message, user_data)
        
        else:
            bot.send_message(
                message.chat.id,
                "Извините, не совсем понял. Давайте начнём сначала?",
                reply_markup=types.ReplyKeyboardRemove()
            )
            handle_start(bot, message, user_data)
            
    except Exception as e:
        logger.error(f"Ошибка в handle_action: {e}", exc_info=True)
        bot.send_message(
            message.chat.id,
            "Извините, произошла ошибка. Попробуйте позже."
        )

def handle_contact(bot, message: types.Message, user_data: dict):
    """
    Обработка контакта пользователя
    """
    try:
        user_id = message.from_user.id
        
        if user_id not in user_data:
            user_data[user_id] = {}
        
        user_data[user_id]['contact'] = message.text
        logger.info(f"Пользователь {user_id} оставил контакт: {message.text}")
        
        from config import MANAGER_CHAT_ID
        from utils.messages import MANAGER_MESSAGE_TEMPLATE, REGISTRATION_SUCCESS
        
        # Формируем сообщение для менеджера
        data = user_data[user_id]
        manager_message = MANAGER_MESSAGE_TEMPLATE.format(
            goal=data.get('goal', 'не указана'),
            level=data.get('level', 'не указан'),
            contact=data.get('contact', 'не указан'),
            username=message.from_user.username or 'нет username',
            user_id=user_id
        )
        
        try:
            bot.send_message(MANAGER_CHAT_ID, manager_message)
            logger.info(f"Сообщение отправлено менеджеру для пользователя {user_id}")
        except Exception as e:
            logger.error(f"Ошибка отправки сообщения менеджеру: {e}")
        
        bot.send_message(
            message.chat.id,
            REGISTRATION_SUCCESS
        )
        
        # Очищаем данные пользователя после успешной регистрации
        user_data.pop(user_id, None)
        
    except Exception as e:
        logger.error(f"Ошибка в handle_contact: {e}", exc_info=True)
        bot.send_message(
            message.chat.id,
            "Извините, произошла ошибка. Попробуйте позже."
        )

def handle_question(bot, message: types.Message, user_data: dict):
    """
    Обработка вопроса пользователя
    """
    try:
        question = message.text.lower()
        logger.info(f"Вопрос от пользователя {message.from_user.id}: {question}")
        
        from utils.messages import (
            QUESTION_SCHEDULE, 
            QUESTION_TEACHER, 
            QUESTION_GENERAL
        )
        from handlers.price_handler import show_prices
        
        if 'цена' in question or 'стоимость' in question or 'сколько' in question:
            show_prices(bot, message, user_data)
        elif 'график' in question or 'расписание' in question or 'когда' in question:
            bot.send_message(message.chat.id, QUESTION_SCHEDULE)
        elif 'преподаватель' in question or 'учитель' in question:
            bot.send_message(message.chat.id, QUESTION_TEACHER)
        else:
            bot.send_message(message.chat.id, QUESTION_GENERAL)
            
    except Exception as e:
        logger.error(f"Ошибка в handle_question: {e}", exc_info=True)
        bot.send_message(
            message.chat.id,
            "Извините, произошла ошибка. Попробуйте позже."
        )
