#!/usr/bin/env python3
import os

def get_virtual_env_name():
    """
    Получает имя текущей виртуальной среды через переменную окружения VIRTUAL_ENV.
    Возвращает путь к среде или сообщение об отсутствии активной среды.

    os.environ — словарь в Python, содержащий все переменные окружения текущей сессии
    .get('VIRTUAL_ENV') — безопасный способ получить значение переменной окружения:
        если переменная существует, возвращает её значение (путь к виртуальной среде);
        если переменной нет, возвращает None (без ошибки).
    """
    virtual_env = os.environ.get('VIRTUAL_ENV')
    if virtual_env:
        return f"Your current virtual env is {virtual_env}"
    else:
        return "No virtual environment is currently active"

def main():
    try:
        result = get_virtual_env_name()
        print(result)
    except Exception as e:
        print(f"Error: {e}")

if __name__ == '__main__':
    main()

# os.environ.get('VIRTUAL_ENV'):
#
# если переменная окружения VIRTUAL_ENV существует — возвращает её значение;
# если переменной нет — возвращает None без выброса исключения;
#
# os.environ['VIRTUAL_ENV'] (альтернативный вариант, вызов ошибки):
#
# если переменная существует — возвращает значение;
# если переменной нет — выбрасывает исключение KeyError: 'VIRTUAL_ENV'.
