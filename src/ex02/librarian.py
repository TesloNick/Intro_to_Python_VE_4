import subprocess
import sys
import os
import zipfile
from pathlib import Path

def is_correct_environment():
    """Проверяет, что скрипт запущен в нужной виртуальной среде."""
    # sys.prefix - путь к текущему вирт окружению
    if sys.prefix == sys.base_prefix:
        raise EnvironmentError("Скрипт должен быть запущен в виртуальном окружении.")

def install_libraries():
    """Устанавливает библиотеки через requirements.txt."""
    requirements_content = "beautifulsoup4\npytest\n"

    with open('requirements.txt', 'w') as f:
        f.write(requirements_content)

    result = subprocess.run(
        [sys.executable, '-m', 'pip', 'install', '-r', 'requirements.txt'],
        capture_output=True, text=True
    )

    if result.returncode != 0:
        raise RuntimeError(f"Ошибка при установке библиотек: {result.stderr}")

def get_installed_packages():
    """Получает список установленных пакетов."""
    result = subprocess.run(
        [sys.executable, '-m', 'pip', 'list', '--format=freeze'],
        capture_output=True, text=True
    )

    if result.returncode != 0:
        raise RuntimeError(f"Ошибка при получении списка пакетов: {result.stderr}")

    return result.stdout.strip().split('\n')

def save_requirements(packages):
    """Сохраняет список пакетов в requirements.txt."""
    with open('requirements.txt', 'w') as f:
        for package in packages:
            f.write(package + '\n')

def create_environment_archive(archive_name='lashawbe.zip'):
    """Создаёт архив с виртуальным окружением."""
    venv_path = Path(sys.prefix)

    # zipfile.ZIP_DEFLATED — сжатие файлов внутри архива
    # rglob('*') — рекурсивно находит все файлы и папки внутри venv_path (включая подпапки), перебирает каждый элемент по очереди
    # проверяет, что текущий элемент — файл (а не папка), папки автоматически создаются в архиве при записи файлов внутри них, поэтому отдельно их добавлять не нужно.
    # arcname = file_path.relative_to(venv_path.parent), вычисляет относительный путь файла относительно родительской папки окружения.

    with zipfile.ZipFile(archive_name, 'w', zipfile.ZIP_DEFLATED) as zipf:
        for file_path in venv_path.rglob('*'):
            if file_path.is_file():
                arcname = file_path.relative_to(venv_path.parent)
                zipf.write(file_path, arcname)

def main():
    try:
        is_correct_environment()

        print("Установка библиотек...")
        install_libraries()

        print("Получение списка установленных пакетов...")
        installed_packages = get_installed_packages()

        print("Сохранение в requirements.txt...")
        save_requirements(installed_packages)

        print("Создание архива с окружением...")
        create_environment_archive()

        print(f"\nУстановленные пакеты:")
        for package in installed_packages:
            print(f" {package}")
        print(f"\nАрхив окружения сохранён как 'lashawbe.zip'")

    except Exception as e:
        print(f"Произошла ошибка: {e}")
        sys.exit(1)

if __name__ == '__main__':
    main()
