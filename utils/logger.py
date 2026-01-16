"""
Настройка логирования
"""
import logging
import sys
from config import LOG_LEVEL

def setup_logger(name: str = __name__) -> logging.Logger:
    """
    Настройка логгера с форматированием
    """
    logger = logging.getLogger(name)
    logger.setLevel(getattr(logging, LOG_LEVEL.upper(), logging.INFO))
    
    # Обработчик для консоли
    console_handler = logging.StreamHandler(sys.stdout)
    console_handler.setLevel(logging.INFO)
    
    # Формат логов
    formatter = logging.Formatter(
        '%(asctime)s - %(name)s - %(levelname)s - %(message)s',
        datefmt='%Y-%m-%d %H:%M:%S'
    )
    console_handler.setFormatter(formatter)
    
    # Добавляем обработчик только если его еще нет
    if not logger.handlers:
        logger.addHandler(console_handler)
    
    return logger
