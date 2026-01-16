"""
Клавиатуры для бота
"""
from telebot import types

def create_goal_keyboard() -> types.ReplyKeyboardMarkup:
    """Создает клавиатуру для выбора цели изучения"""
    markup = types.ReplyKeyboardMarkup(resize_keyboard=True, one_time_keyboard=True)
    markup.add('Разговорный английский', 'Подготовка к экзаменам')
    markup.add('Для работы', 'Для переезда')
    markup.add('Для учебы', 'Другое')
    return markup

def create_level_keyboard() -> types.ReplyKeyboardMarkup:
    """Создает клавиатуру для выбора уровня"""
    markup = types.ReplyKeyboardMarkup(resize_keyboard=True, one_time_keyboard=True)
    markup.add('Начальный (A1-A2)', 'Средний (B1-B2)')
    markup.add('Продвинутый (C1-C2)', 'Не знаю')
    return markup

def create_action_keyboard() -> types.ReplyKeyboardMarkup:
    """Создает клавиатуру для действий"""
    markup = types.ReplyKeyboardMarkup(resize_keyboard=True, one_time_keyboard=True)
    markup.add('Записаться на пробный урок')
    markup.add('Задать вопрос', 'Узнать цены')
    return markup

def create_price_keyboard() -> types.ReplyKeyboardMarkup:
    """Создает клавиатуру после показа цен"""
    markup = types.ReplyKeyboardMarkup(resize_keyboard=True, one_time_keyboard=True)
    markup.add('Записаться на пробный урок')
    markup.add('Задать другой вопрос')
    return markup
