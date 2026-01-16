import telebot
from telebot import types

BOT_TOKEN = '8144852016:AAGijmkLLMUUjdwjgatS2tbbm-HpAnJo_tE'
MANAGER_CHAT_ID  = 6167046254
bot = telebot.TeleBot(BOT_TOKEN)

user_data = {}

@bot.message_handler(commands=['start'])
def start(message):
    user_id = message.from_user.id
    user_data[user_id] = {}
    
    bot.send_message(
        message.chat.id,
        "Здравствуйте! 👋\n\n"
        "Я виртуальный ассистент школы английского языка.\n"
        "Помогу вам подобрать подходящий курс и записаться на пробный урок.\n\n"
        "Расскажите, пожалуйста, какая у вас цель изучения английского?"
    )
    
    markup = types.ReplyKeyboardMarkup(resize_keyboard=True, one_time_keyboard=True)
    markup.add('Разговорный английский', 'Подготовка к экзаменам')
    markup.add('Для работы', 'Для переезда')
    markup.add('Для учебы', 'Другое')
    
    bot.send_message(message.chat.id, "Выберите цель:", reply_markup=markup)
    bot.register_next_step_handler(message, get_goal)

def get_goal(message):
    user_id = message.from_user.id
    user_data[user_id]['goal'] = message.text
    
    bot.send_message(
        message.chat.id,
        f"Отлично! {message.text} — важная цель.\n\n"
        "Скажите, каков ваш текущий уровень английского?"
    )
    
    markup = types.ReplyKeyboardMarkup(resize_keyboard=True, one_time_keyboard=True)
    markup.add('Начальный (A1-A2)', 'Средний (B1-B2)')
    markup.add('Продвинутый (C1-C2)', 'Не знаю')
    
    bot.send_message(message.chat.id, "Выберите уровень:", reply_markup=markup)
    bot.register_next_step_handler(message, get_level)

def get_level(message):
    user_id = message.from_user.id
    user_data[user_id]['level'] = message.text
    
    bot.send_message(
        message.chat.id,
        "Понятно, спасибо!\n\n"
        "Предлагаю записаться на бесплатный пробный урок.\n"
        "На нём вы сможете познакомиться с преподавателем и методикой обучения."
    )
    
    markup = types.ReplyKeyboardMarkup(resize_keyboard=True, one_time_keyboard=True)
    markup.add('Записаться на пробный урок')
    markup.add('Задать вопрос', 'Узнать цены')
    
    bot.send_message(message.chat.id, "Что хотите сделать?", reply_markup=markup)
    bot.register_next_step_handler(message, handle_action)

def handle_action(message):
    user_id = message.from_user.id
    
    if 'Записаться' in message.text:
        bot.send_message(
            message.chat.id,
            "Отлично! Напишите, пожалуйста, ваше имя и номер телефона.\n\n"
            "Например: Анна, +7 701 234 5678",
            reply_markup=types.ReplyKeyboardRemove()
        )
        bot.register_next_step_handler(message, get_contact)
    
    elif 'вопрос' in message.text.lower():
        bot.send_message(
            message.chat.id,
            "Конечно! Задавайте ваш вопрос, я постараюсь помочь.",
            reply_markup=types.ReplyKeyboardRemove()
        )
        bot.register_next_step_handler(message, answer_question)
    
    elif 'цены' in message.text.lower() or 'Узнать цены' in message.text:
        show_prices(message)
    
    else:
        bot.send_message(
            message.chat.id,
            "Извините, не совсем понял. Давайте начнём сначала?",
            reply_markup=types.ReplyKeyboardRemove()
        )
        start(message)

def get_contact(message):
    user_id = message.from_user.id
    user_data[user_id]['contact'] = message.text
    
    # Формируем сообщение для менеджера
    data = user_data[user_id]
    manager_message = (
        "🆕 НОВАЯ ЗАЯВКА НА ПРОБНЫЙ УРОК\n\n"
        f"Цель: {data.get('goal', 'не указана')}\n"
        f"Уровень: {data.get('level', 'не указан')}\n"
        f"Контакт: {data.get('contact', 'не указан')}\n"
        f"Telegram: @{message.from_user.username or 'нет username'}"
    )
    
    bot.send_message(MANAGER_CHAT_ID, manager_message)
    
    bot.send_message(
        message.chat.id,
        "Спасибо! ✅\n\n"
        "Ваша заявка принята.\n"
        "Наш менеджер свяжется с вами в ближайшее время для согласования времени урока.\n\n"
        "До встречи на занятии! 🎓"
    )

def answer_question(message):
    question = message.text.lower()
    
    # Простая обработка частых вопросов
    if 'цена' in question or 'стоимость' in question or 'сколько' in question:
        show_prices(message)
    elif 'график' in question or 'расписание' in question or 'когда' in question:
        bot.send_message(
            message.chat.id,
            "Занятия проводятся в удобное для вас время.\n"
            "График обсуждается индивидуально с преподавателем.\n\n"
            "Хотите записаться на пробный урок?"
        )
    elif 'преподаватель' in question or 'учитель' in question:
        bot.send_message(
            message.chat.id,
            "Все наши преподаватели имеют международные сертификаты и опыт работы от 3 лет.\n"
            "На пробном уроке вы познакомитесь с вашим будущим преподавателем.\n\n"
            "Записаться на пробный урок?"
        )
    else:
        bot.send_message(
            message.chat.id,
            "Хороший вопрос!\n"
            "Для детального ответа лучше поговорить с нашим менеджером.\n\n"
            "Оставьте ваш контакт, и мы свяжемся с вами."
        )

def show_prices(message):
    bot.send_message(
        message.chat.id,
        "💰 Наши тарифы:\n\n"
        "Индивидуальные занятия:\n"
        "• 8 уроков — 40 000 тг\n"
        "• 16 уроков — 75 000 тг\n\n"
        "Групповые занятия (до 4 человек):\n"
        "• 8 уроков — 25 000 тг\n"
        "• 16 уроков — 45 000 тг\n\n"
        "Первый урок бесплатно! 🎁\n\n"
        "Записаться на пробный урок?"
    )
    
    markup = types.ReplyKeyboardMarkup(resize_keyboard=True, one_time_keyboard=True)
    markup.add('Записаться на пробный урок')
    markup.add('Задать другой вопрос')
    
    bot.send_message(message.chat.id, "Что хотите сделать?", reply_markup=markup)
    bot.register_next_step_handler(message, handle_action)

@bot.message_handler(commands=['help'])
def help_command(message):
    bot.send_message(
        message.chat.id,
        "Я помогу вам:\n\n"
        "✅ Узнать о наших курсах\n"
        "✅ Выбрать подходящую программу\n"
        "✅ Записаться на пробный урок\n"
        "✅ Ответить на вопросы\n\n"
        "Просто напишите /start чтобы начать!"
    )

@bot.message_handler(func=lambda message: True)
def echo_all(message):
    bot.send_message(
        message.chat.id,
        "Давайте я помогу вам!\n"
        "Нажмите /start чтобы начать консультацию."
    )

if __name__ == '__main__':
    print("Бот запущен...")
    bot.infinity_polling()