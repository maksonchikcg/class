import sys
import subprocess
import os

print("="*60)
print("ДИАГНОСТИКА ПРОБЛЕМ С ИМПОРТОМ")
print("="*60)

# 1. Проверяем Python
print("\n[1] ПУТЬ К PYTHON:")
print(f"sys.executable = {sys.executable}")
print(f"sys.version = {sys.version}")

# 2. Проверяем пути поиска
print("\n[2] ПУТИ ДЛЯ ИМПОРТА БИБЛИОТЕК:")
for path in sys.path:
    if 'site-packages' in path or 'dist-packages' in path:
        print(f"  📁 {path}")

# 3. Пробуем установить библиотеку прямо сейчас
print("\n[3] УСТАНАВЛИВАЕМ BИБЛИОТЕКУ...")
try:
    # Устанавливаем pyTelegramBotAPI
    subprocess.check_call([sys.executable, "-m", "pip", "install", "pyTelegramBotAPI"])
    print("✅ Библиотека установлена!")
except Exception as e:
    print(f"❌ Ошибка установки: {e}")

# 4. Проверяем установленные библиотеки
print("\n[4] ПРОВЕРЯЕМ УСТАНОВЛЕННЫЕ БИБЛИОТЕКИ:")
try:
    import pkg_resources
    installed = [pkg.key for pkg in pkg_resources.working_set]
    print(f"Всего установлено: {len(installed)} библиотек")
    
    # Ищем telegram
    telegram_libs = [pkg for pkg in installed if 'telegram' in pkg.lower()]
    if telegram_libs:
        print("✅ Найдены библиотеки Telegram:", telegram_libs)
    else:
        print("❌ Библиотеки Telegram не найдены!")
        
except ImportError:
    print("Не могу проверить установленные библиотеки")

# 5. Пробуем импортировать
print("\n[5] ПРОВЕРКА ИМПОРТА telebot...")
try:
    import telebot
    print("✅ telebot импортируется успешно!")

except ImportError as e:
    print(f"❌ Ошибка импорта telebot: {e}")
    print("\n[6] ПРОБУЕМ АЛЬТЕРНАТИВНЫЕ СПОСОБЫ...")
    
    # Пробуем добавить пути вручную
    print("\nДобавляем пути вручную...")
    possible_paths = [
        os.path.join(os.path.dirname(sys.executable), "Lib", "site-packages"),
        os.path.join(os.path.expanduser("~"), "AppData", "Local", "Programs", "Python", "Python39", "Lib", "site-packages"),
        os.path.join(os.path.expanduser("~"), "AppData", "Local", "Programs", "Python", "Python310", "Lib", "site-packages"),
        os.path.join(os.path.expanduser("~"), "AppData", "Local", "Programs", "Python", "Python311", "Lib", "site-packages"),
        os.path.join(os.path.expanduser("~"), "AppData", "Local", "Programs", "Python", "Python312", "Lib", "site-packages"),
        os.path.join(os.path.expanduser("~"), ".local", "lib", "python3.9", "site-packages"),
        os.path.join(os.path.expanduser("~"), ".local", "lib", "python3.10", "site-packages"),
    ]
    
    for path in possible_paths:
        if os.path.exists(path):
            print(f"  Добавляю путь: {path}")
            sys.path.insert(0, path)
    
    # Пробуем снова
    try:
        import telebot
        print("✅ УРА! telebot импортируется после добавления путей!")
    except ImportError:
        print("❌ Все равно не получается...")

print("\n" + "="*60)
print("РЕКОМЕНДАЦИИ:")
print("1. Закройте все окна с Python")
print("2. Перезапустите компьютер")
print("3. Запустите заново")
print("="*60)

input("\nНажмите Enter для выхода...")