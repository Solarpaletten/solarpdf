"""
SOLARPDF Logger Module
Простая система логирования для всех модулей проекта
"""

def log(*args):
    """
    Базовая функция логирования
    Формат: [SOLARPDF] сообщение
    """
    print("[SOLARPDF]", *args)


def log_error(*args):
    """
    Логирование ошибок
    Формат: [SOLARPDF ERROR] сообщение
    """
    print("[SOLARPDF ERROR]", *args)


def log_success(*args):
    """
    Логирование успешных операций
    Формат: [SOLARPDF ✓] сообщение
    """
    print("[SOLARPDF ✓]", *args)
