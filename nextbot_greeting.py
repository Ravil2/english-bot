"""
Скрипт для Nextbot.kz
Приветствует клиента в зависимости от времени суток и поздравляет с праздниками РК
Согласно документации: https://doc.nextbot.ru/functional/functions/sending-result/python
В закрытой среде нельзя использовать import, только встроенные функции Python
"""

def main(args):
    """
    Главная функция скрипта
    
    Args:
        args: словарь с аргументами
            - dateStringUseFunction: Дата/время функции (текст)
    
    Returns:
        dict: Результат выполнения функции
    """
    try:
        # Получаем дату/время из аргументов
        date_string = args.get("dateStringUseFunction", "")
        
        if not date_string:
            return {
                "ok": False,
                "error": "Не указана дата/время"
            }
        
        # Парсим дату вручную без использования datetime
        # Поддерживаем форматы: "2024-01-15 14:30:00", "2024-01-15T14:30:00", "15.01.2024 14:30"
        hour = 12  # По умолчанию полдень
        month = 1
        day = 1
        
        try:
            # Пробуем разные форматы
            if "T" in date_string:
                # ISO формат: "2024-01-15T14:30:00"
                parts = date_string.split("T")
                date_part = parts[0]
                time_part = parts[1] if len(parts) > 1 else "12:00:00"
            elif " " in date_string:
                # Формат с пробелом: "2024-01-15 14:30:00" или "15.01.2024 14:30"
                parts = date_string.split(" ")
                date_part = parts[0]
                time_part = parts[1] if len(parts) > 1 else "12:00:00"
            else:
                # Только дата: "2024-01-15" или "15.01.2024"
                date_part = date_string
                time_part = "12:00:00"
            
            # Парсим время
            time_parts = time_part.split(":")
            if len(time_parts) >= 1:
                hour = int(time_parts[0])
            
            # Парсим дату
            if "-" in date_part:
                # Формат: "2024-01-15"
                date_parts = date_part.split("-")
                if len(date_parts) >= 3:
                    month = int(date_parts[1])
                    day = int(date_parts[2])
            elif "." in date_part:
                # Формат: "15.01.2024"
                date_parts = date_part.split(".")
                if len(date_parts) >= 3:
                    day = int(date_parts[0])
                    month = int(date_parts[1])
        except:
            # Если не удалось распарсить, используем значения по умолчанию
            pass
        
        # Определяем время суток
        if 5 <= hour < 12:
            greeting = "Доброе утро"
        elif 12 <= hour < 17:
            greeting = "Добрый день"
        elif 17 <= hour < 22:
            greeting = "Добрый вечер"
        else:
            greeting = "Доброй ночи"
        
        # Проверяем праздники РК
        holiday_message = check_kazakhstan_holidays(month, day)
        
        # Формируем итоговое сообщение
        message = greeting + "!"
        
        if holiday_message:
            message += " " + holiday_message
        
        return {
            "ok": True,
            "result": message
        }
        
    except Exception as e:
        return {
            "ok": False,
            "error": str(e)
        }


def check_kazakhstan_holidays(month, day):
    """
    Проверяет, является ли дата праздником РК
    
    Args:
        month: месяц (1-12)
        day: день месяца
    
    Returns:
        str: Поздравление с праздником или пустая строка
    """
    # Праздники РК (фиксированные даты)
    holidays = {
        (1, 1): "С Новым годом!",
        (1, 2): "С Новым годом!",
        (1, 7): "С Рождеством Христовым!",
        (3, 8): "С Международным женским днем!",
        (3, 21): "С Наурыз мейрамы!",
        (3, 22): "С Наурыз мейрамы!",
        (3, 23): "С Наурыз мейрамы!",
        (5, 1): "С Днем единства народа Казахстана!",
        (5, 7): "С Днем защитника Отечества!",
        (5, 9): "С Днем Победы!",
        (6, 6): "С Днем столицы!",
        (7, 6): "С Днем столицы!",
        (8, 30): "С Днем Конституции Республики Казахстан!",
        (12, 1): "С Днем Первого Президента Республики Казахстан!",
        (12, 16): "С Днем Независимости Республики Казахстан!",
        (12, 17): "С Днем Независимости Республики Казахстан!",
    }
    
    # Проверяем фиксированные праздники
    if (month, day) in holidays:
        return holidays[(month, day)]
    
    return ""
