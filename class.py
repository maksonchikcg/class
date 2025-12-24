import telebot
from telebot import types
import json
import os
from datetime import datetime

# ================= НАСТРОЙКИ =================
TOKEN = "8575583971:AAHiwJXR_CArrq_rvl0ifGZKRwrv2tac3l8"
ADMIN_ID = 7014050440  
ADMIN_USERNAME = "@palkaxxx"
WELCOME_PHOTO_ID = "AgACAgIAAxkBAAOSaUqDrTsB7nhrEcgmBQ8UOoaAI00AAl0Paxuz3FBK0AkmvgzQE4gBAAMCAAN4AAM2BA"

bot = telebot.TeleBot(TOKEN)
DATA_FILE = "class_data.json"

# ========= СПИСОК ОДНОКЛАССНИКОВ (31 ЧЕЛОВЕК) =========
CLASSMATES = [
    "Алымов Михаил",
    "Андрейчик Максим", 
    "Антошко Анастасия",
    "Власова Юлия",
    "Гаранина Дарья",
    "Двинина Ксения",
    "Дмитриев Максим",
    "Дюльгер Валерия",
    "Зуева Наталья",
    "Иванов Александр",
    "Исаев Данила",
    "Колесников Павел",
    "Кучеров Павел",
    "Ласая Полина",
    "Оспинников Артем",
    "Осыкина Василиса",
    "Павлусенко Иван",
    "Попова Олеся",
    "Прищепа Полина",
    "Савинов Владислав",
    "Саитова Ксения",
    "Сащиков Арсений",
    "Солянникова Анастасия",
    "Таранец Максим",
    "Теплых Степан",
    "Теряев Иван",
    "Тиханская Екатерина",
    "Тиханский Артем",
    "Тихонова Светлана",
    "Фомченкова Александра",
    "Хмель Кирилл"
]

# ========= ФУНКЦИИ ДЛЯ РАБОТЫ С ДАННЫМИ =========
def load_data():
    """Загрузить данные из файла"""
    try:
        if os.path.exists(DATA_FILE):
            with open(DATA_FILE, 'r', encoding='utf-8') as f:
                data = json.load(f)
                print(f"✅ Данные загружены из {DATA_FILE} ({len(data)} записей)")
                return data
        else:
            print(f"📁 Файл {DATA_FILE} не найден. Создаю новый...")
            # Создаем пустой файл
            with open(DATA_FILE, 'w', encoding='utf-8') as f:
                json.dump({}, f, ensure_ascii=False, indent=2)
            print(f"✅ Создан новый файл {DATA_FILE}")
            return {}
            
    except json.JSONDecodeError:
        print(f"❌ Файл {DATA_FILE} поврежден. Создаю новый...")
        # Создаем новый файл
        with open(DATA_FILE, 'w', encoding='utf-8') as f:
            json.dump({}, f, ensure_ascii=False, indent=2)
        return {}
        
    except Exception as e:
        print(f"❌ Ошибка загрузки данных: {e}")
        return {}

def save_data(data):
    """Сохранить данные в файл"""
    with open(DATA_FILE, 'w', encoding='utf-8') as f:
        json.dump(data, f, ensure_ascii=False, indent=2)

def get_person_data(name):
    """Получить данные конкретного человека"""
    data = load_data()
    return data.get(name, {})

def update_person_data(name, new_data):
    """Обновить данные человека"""
    data = load_data()
    if name not in data:
        data[name] = {}
    
    for key, value in new_data.items():
        if value: 
            data[name][key] = value
    
    save_data(data)
    return data[name]

def is_admin(user_id):
    """Проверка, является ли пользователь админом"""
    return user_id == ADMIN_ID

# ========= КОМАНДА /START - ГЛАВНОЕ МЕНЮ =========
@bot.message_handler(commands=['start'])
def start_command(message):
    """Главное меню с фото и текстом в одном сообщении"""
    
    WELCOME_PHOTO_ID = "AgACAgIAAxkBAAOSaUqDrTsB7nhrEcgmBQ8UOoaAI00AAl0Paxuz3FBK0AkmvgzQE4gBAAMCAAN4AAM2BA"

    caption_text = (
        "👋 Приветствую вас, это наш особенный класс <s>дегенератов</s> любимых одноклассников!\n\n"
        "ℹ️ *Примечание:* Все данные предоставлены самими участниками. "
        "Автор не добавляет ничего от себя и не несет ответственности за ваши данные.\n\n"
        "*Выберите действие:*"
    )

    markup = types.ReplyKeyboardMarkup(resize_keyboard=True, row_width=2)

    btn1 = types.KeyboardButton("👤 Посмотреть список")
    btn2 = types.KeyboardButton("📝 Добавить данные")
    btn3 = types.KeyboardButton("📸 Получить ID фото")
    btn4 = types.KeyboardButton("📊 Статистика")
    btn5 = types.KeyboardButton("❓ Помощь")
    
    markup.add(btn1, btn2, btn3, btn4, btn5)
    
    try:
        bot.send_photo(
            message.chat.id,
            WELCOME_PHOTO_ID,
            caption=caption_text,
            reply_markup=markup,
            parse_mode='HTML'
        )
    except Exception as e:
        print(f"Ошибка отправки фото: {e}")
        bot.send_message(
            message.chat.id,
            caption_text,
            reply_markup=markup,
            parse_mode='HTML'
        )

# ========= КОМАНДА ПОЛУЧИТЬ ID ФОТО =========
@bot.message_handler(commands=['fileid'])
@bot.message_handler(func=lambda msg: msg.text == "📸 Получить ID фото")
def get_file_id_command(message):
    """Получить file_id фото - просто отправьте фото"""
    
    # ПРОВЕРКА АДМИНА
    if not is_admin(message.from_user.id):
        bot.reply_to(message, f"❌ Для получения ID фото свяжитесь с админом {ADMIN_USERNAME}")
        return
    
    help_text = (
        "📸 *Как получить File ID фото:*\n\n"
        "1. Просто отправьте мне фото (любое)\n"
        "2. Я сразу пришлю вам его File ID\n"
        "3. Скопируйте этот ID\n\n"
        "⚠️ *Фото должно быть отправлено как фото, а не как файл!*\n\n"
        "📋 *Использование ID:*\n"
        "Используйте команду `/photo` чтобы добавить фото к человеку"
    )
    
    bot.send_message(message.chat.id, help_text, parse_mode='Markdown')

# ========= ОБРАБОТКА ФОТО (автоматически дает ID) =========
@bot.message_handler(content_types=['photo'])
def handle_photo(message):
    """Автоматически обрабатывает отправленные фото"""
    file_id = message.photo[-1].file_id
    file_size = message.photo[-1].file_size if hasattr(message.photo[-1], 'file_size') else "неизвестно"
    
    response = (
        f"✅ *Фото получено!*\n\n"
        f"📁 *File ID:*\n"
        f"`{file_id}`\n\n"
        f"📏 *Размер:* {file_size} байт\n\n"
        f"📋 *Чтобы добавить это фото к человеку:*\n"
        f"1. Скопируйте File ID выше\n"
        f"2. Используйте команду:\n"
        f"`/photo Алымов_Михаил {file_id}`\n\n"
        f"💡 *Пример:*\n"
        f"`/photo Алымов_Михаил {file_id[:20]}...`"
    )
    
    bot.reply_to(message, response, parse_mode='Markdown')

    print(f"[{datetime.now()}] Получено фото от @{message.from_user.username}")
    print(f"File ID: {file_id}")

# ========= КОМАНДА ПОСМОТРЕТЬ СПИСОК =========
@bot.message_handler(commands=['list'])
@bot.message_handler(func=lambda msg: msg.text == "👤 Посмотреть список")
def list_command(message):
    """Показать список всех одноклассников"""
    data = load_data()

    markup = types.InlineKeyboardMarkup(row_width=2)
    
    for person in CLASSMATES:
        person_data = data.get(person, {})
        
        has_photo = "📷" if person_data.get('photo') else ""
        has_desc = "📝" if person_data.get('description') else ""
        has_quote = "💬" if person_data.get('quote') else ""
        
        status = "✅" if has_photo or has_desc or has_quote else "👤"
        
        button_text = f"{status} {person} {has_photo}{has_desc}{has_quote}".strip()

        callback_data = f"view_{person.replace(' ', '_')}"
        markup.add(types.InlineKeyboardButton(button_text, callback_data=callback_data))

    markup.add(types.InlineKeyboardButton("🔄 Обновить список", callback_data="refresh_list"))
    
    bot.send_message(
        message.chat.id,
        "👥 *Список одноклассников:*\n\n"
        "✅ - есть данные\n👤 - нет данных\n"
        "📷 - есть фото\n📝 - есть описание\n💬 - есть цитата\n\n"
        "Нажмите на имя чтобы посмотреть информацию:",
        reply_markup=markup,
        parse_mode='Markdown'
    )

# ========= КОМАНДА ДОБАВИТЬ/ИЗМЕНИТЬ ДАННЫЕ =========
@bot.message_handler(commands=['add'])
@bot.message_handler(func=lambda msg: msg.text == "📝 Добавить данные")
def add_data_command(message):
    """Добавить или изменить данные человека"""
    
    # ПРОВЕРКА АДМИНА
    if not is_admin(message.from_user.id):
        bot.reply_to(message, f"❌ Для добавления данных свяжитесь с админом {ADMIN_USERNAME}")
        return

    markup = types.InlineKeyboardMarkup(row_width=2)
    
    for person in CLASSMATES:
        callback_data = f"add_{person.replace(' ', '_')}"
        markup.add(types.InlineKeyboardButton(person, callback_data=callback_data))
    
    help_text = (
        "📝 *Добавление/изменение данных:*\n\n"
        "1. Выберите человека из списка ниже\n"
        "2. Я покажу текущие данные\n"
        "3. Используйте команды для обновления:\n\n"
        "📸 *Добавить фото:*\n"
        "`/photo Алымов_Михаил FILE_ID`\n\n"
        "📝 *Добавить описание:*\n"
        "`/desc Алымов_Михаил Текст описания`\n\n"
        "💬 *Добавить цитату:*\n"
        "`/quote Алымов_Михаил Текст цитаты`\n\n"
        "Выберите человека:"
    )
    
    bot.send_message(message.chat.id, help_text, reply_markup=markup, parse_mode='Markdown')

# ========= КОМАНДЫ ДЛЯ ОТДЕЛЬНЫХ ПОЛЕЙ =========
@bot.message_handler(commands=['photo'])
def add_photo_command(message):
    """Добавить фото человеку"""
    # ПРОВЕРКА АДМИНА
    if not is_admin(message.from_user.id):
        bot.reply_to(message, f"❌ Для добавления данных свяжитесь с админом {ADMIN_USERNAME}")
        return
    
    args = message.text.split()[1:]
    
    if len(args) < 2:
        bot.reply_to(
            message,
            "📸 *Формат команды:*\n"
            "`/photo Имя_Фамилия FILE_ID`\n\n"
            "*Пример:*\n"
            "`/photo Алымов_Михаил AgACAgIAAxkBAAIB...`\n\n"
            "📎 Чтобы получить FILE_ID, просто отправьте мне фото",
            parse_mode='Markdown'
        )
        return

    name_parts = args[:-1]
    file_id = args[-1]
    
    name = ' '.join(name_parts).replace('_', ' ')
    
    if name not in CLASSMATES:
        bot.reply_to(message, f"❌ *{name}* не найден в списке одноклассников\n\nПроверьте написание или используйте `/list` чтобы увидеть список", parse_mode='Markdown')
        return
 
    update_person_data(name, {'photo': file_id})
    
    bot.reply_to(
        message,
        f"✅ Фото добавлено для *{name}*\n\n"
        f"📋 *Посмотреть:* `/view {name.replace(' ', '_')}`",
        parse_mode='Markdown'
    )

@bot.message_handler(commands=['desc'])
def add_description_command(message):
    """Добавить описание человеку"""
    # ПРОВЕРКА АДМИНА
    if not is_admin(message.from_user.id):
        bot.reply_to(message, f"❌ Для добавления данных свяжитесь с админом {ADMIN_USERNAME}")
        return
    
    args = message.text.split()[1:]
    
    if len(args) < 2:
        bot.reply_to(
            message,
            "📝 *Формат команды:*\n"
            "`/desc Имя_Фамилия Текст описания`\n\n"
            "*Пример:*\n"
            "`/desc Алымов_Михаил Самый веселый парень в классе`\n\n"
            "💡 *Можно писать несколько слов:*\n"
            "`/desc Алымов_Михаил Очень активный и веселый парень`",
            parse_mode='Markdown'
        )
        return

    name = args[0].replace('_', ' ')
    description = ' '.join(args[1:])
    
    if name not in CLASSMATES:
        bot.reply_to(message, f"❌ *{name}* не найден в списке одноклассников\n\nПроверьте написание или используйте `/list` чтобы увидеть список", parse_mode='Markdown')
        return

    update_person_data(name, {'description': description})
 
    desc_preview = description[:50] + "..." if len(description) > 50 else description
    
    bot.reply_to(
        message,
        f"✅ Описание добавлено для *{name}*\n\n"
        f"📝 *Текст:* {desc_preview}\n\n"
        f"📋 *Посмотреть:* `/view {name.replace(' ', '_')}`",
        parse_mode='Markdown'
    )

@bot.message_handler(commands=['quote'])
def add_quote_command(message):
    """Добавить цитату человеку"""
    # ПРОВЕРКА АДМИНА
    if not is_admin(message.from_user.id):
        bot.reply_to(message, f"❌ Для добавления данных свяжитесь с админом {ADMIN_USERNAME}")
        return
    
    args = message.text.split()[1:]
    
    if len(args) < 2:
        bot.reply_to(
            message,
            "💬 *Формат команды:*\n"
            "`/quote Имя_Фамилия Текст цитаты`\n\n"
            "*Пример:*\n"
            "`/quote Алымов_Михаил Жизнь прекрасна!`\n\n"
            "💡 *Можно писать несколько слов:*\n"
            "`/quote Алымов_Михаил Все будет хорошо, я уверен!`",
            parse_mode='Markdown'
        )
        return

    name = args[0].replace('_', ' ')
    quote = ' '.join(args[1:]) 
    
    if name not in CLASSMATES:
        bot.reply_to(message, f"❌ *{name}* не найден в списке одноклассников\n\nПроверьте написание или используйте `/list` чтобы увидеть список", parse_mode='Markdown')
        return

    update_person_data(name, {'quote': quote})
   
    quote_preview = quote[:50] + "..." if len(quote) > 50 else quote
    
    bot.reply_to(
        message,
        f"✅ Цитата добавлена для *{name}*\n\n"
        f"💬 *Текст:* «{quote_preview}»\n\n"
        f"📋 *Посмотреть:* `/view {name.replace(' ', '_')}`",
        parse_mode='Markdown'
    )

# ========= КОМАНДА ПОСМОТРЕТЬ ЧЕЛОВЕКА =========
@bot.message_handler(commands=['view'])
def view_person_command(message):
    """Посмотреть данные конкретного человека"""
    args = message.text.split()[1:]
    
    if not args:
        bot.reply_to(
            message,
            "👤 *Формат команды:*\n"
            "`/view Имя_Фамилия`\n\n"
            "*Пример:*\n"
            "`/view Алымов_Михаил`\n\n"
            "Или используйте `/list` чтобы выбрать из списка",
            parse_mode='Markdown'
        )
        return
    
    name = ' '.join(args).replace('_', ' ')
    show_person_info(message, name)

# ========= ОБРАБОТКА ИНЛАЙН-КНОПОК =========
@bot.callback_query_handler(func=lambda call: True)
def handle_callback(call):
    """Обработка нажатий на inline-кнопки"""
    
    if call.data == 'refresh_list':
        # Обновить список
        bot.delete_message(call.message.chat.id, call.message.message_id)
        list_command(call.message)
        
    elif call.data.startswith('view_'):
        # Просмотр человека
        name = call.data.replace('view_', '').replace('_', ' ')
        show_person_info(call.message, name)
        
    elif call.data.startswith('add_'):
        # Добавление данных человеку
        # ПРОВЕРКА АДМИНА
        if not is_admin(call.from_user.id):
            bot.answer_callback_query(call.id, "❌ Только админ может редактировать", show_alert=True)
            return
        
        name = call.data.replace('add_', '').replace('_', ' ')
        show_edit_menu(call.message, name)
    
    elif call.data.startswith('edit_'):
        # Редактирование конкретного поля
        # ПРОВЕРКА АДМИНА
        if not is_admin(call.from_user.id):
            bot.answer_callback_query(call.id, "❌ Только админ может редактировать", show_alert=True)
            return
        
        parts = call.data.replace('edit_', '').split('_')
        if len(parts) >= 2:
            name = ' '.join(parts[:-1])
            field = parts[-1]
            ask_for_field_value(call.message, name, field)
    
    bot.answer_callback_query(call.id)

def show_person_info(message, name):
    """Показать информацию о человеке"""
    data = get_person_data(name)
    
    text = f"👤 *{name}*\n\n"
    
    if not data:
        text += "🚫 *Нет данных*\n\n"
        text += "*Добавить данные:*\n"
        text += f"`/photo {name.replace(' ', '_')} FILE_ID`\n"
        text += f"`/desc {name.replace(' ', '_')} Описание`\n"
        text += f"`/quote {name.replace(' ', '_')} Цитата`"
    else:
        if data.get('photo'):
            try:
                photo_caption = f"👤 *{name}*\n\n"
                
                if data.get('description'):
                    photo_caption += f"📝 *Описание:*\n{data['description']}\n\n"
                
                if data.get('quote'):
                    photo_caption += f"💬 *Цитата:*\n«{data['quote']}»\n"
                
                bot.send_photo(
                    message.chat.id,
                    data['photo'],
                    caption=photo_caption,
                    parse_mode='Markdown'
                )
             
                if not data.get('description') and not data.get('quote'):
                    markup = types.InlineKeyboardMarkup()
                    if is_admin(message.from_user.id if hasattr(message, 'from_user') else message.chat.id):
                        edit_callback = f"add_{name.replace(' ', '_')}"
                        markup.add(types.InlineKeyboardButton("✏️ Редактировать", callback_data=edit_callback))
                    markup.add(types.InlineKeyboardButton("👥 Весь список", callback_data="refresh_list"))
                    
                    bot.send_message(
                        message.chat.id,
                        f"👤 *{name}*\n📸 Есть фото\n\n",
                        reply_markup=markup,
                        parse_mode='Markdown'
                    )
                    return
                    
            except Exception as e:
                text += "📸 *Фото:* Есть (ошибка отображения)\n"
        else:
            text += "📸 *Фото:* Нет\n"
        
        if data.get('description'):
            text += f"\n📝 *Описание:*\n{data['description']}\n"
        
        if data.get('quote'):
            text += f"\n💬 *Цитата:*\n«{data['quote']}»\n"

    markup = types.InlineKeyboardMarkup()
    
    user_id = None
    if hasattr(message, 'from_user'):
        user_id = message.from_user.id
    elif hasattr(message, 'chat'):
        user_id = message.chat.id
    
    if is_admin(user_id):
        edit_callback = f"add_{name.replace(' ', '_')}"
        markup.add(types.InlineKeyboardButton("✏️ Редактировать", callback_data=edit_callback))
    
    markup.add(types.InlineKeyboardButton("👥 Весь список", callback_data="refresh_list"))
    
    if hasattr(message, 'message_id'):
        try:
            bot.edit_message_text(
                text,
                message.chat.id,
                message.message_id,
                reply_markup=markup,
                parse_mode='Markdown'
            )
        except:
            bot.send_message(message.chat.id, text, reply_markup=markup, parse_mode='Markdown')
    else:
        bot.send_message(message.chat.id, text, reply_markup=markup, parse_mode='Markdown')

def show_edit_menu(message, name):
    """Показать меню редактирования для человека"""
    data = get_person_data(name)
    
    text = f"✏️ *Редактирование: {name}*\n\n"
    
    if data.get('photo'):
        text += "📸 *Фото:* ✅ есть\n"
    else:
        text += "📸 *Фото:* ❌ нет\n"
    
    if data.get('description'):
        desc_preview = data['description'][:30] + "..." if len(data['description']) > 30 else data['description']
        text += f"📝 *Описание:* {desc_preview}\n"
    else:
        text += "📝 *Описание:* ❌ нет\n"
    
    if data.get('quote'):
        quote_preview = data['quote'][:30] + "..." if len(data['quote']) > 30 else data['quote']
        text += f"💬 *Цитата:* «{quote_preview}»\n"
    else:
        text += "💬 *Цитата:* ❌ нет\n"
    
    markup = types.InlineKeyboardMarkup(row_width=2)
    
    btn_photo = types.InlineKeyboardButton("📸 Фото", callback_data=f"edit_{name.replace(' ', '_')}_photo")
    btn_desc = types.InlineKeyboardButton("📝 Описание", callback_data=f"edit_{name.replace(' ', '_')}_desc")
    btn_quote = types.InlineKeyboardButton("💬 Цитата", callback_data=f"edit_{name.replace(' ', '_')}_quote")
    
    markup.add(btn_photo, btn_desc, btn_quote)
    markup.add(types.InlineKeyboardButton("👁️ Посмотреть", callback_data=f"view_{name.replace(' ', '_')}"))
    markup.add(types.InlineKeyboardButton("🔙 Назад", callback_data="refresh_list"))
    
    if hasattr(message, 'message_id'):
        bot.edit_message_text(
            text,
            message.chat.id,
            message.message_id,
            reply_markup=markup,
            parse_mode='Markdown'
        )
    else:
        bot.send_message(message.chat.id, text, reply_markup=markup, parse_mode='Markdown')

def ask_for_field_value(message, name, field):
    """Запросить новое значение для поля"""
    field_names = {
        'photo': 'фото (File ID)',
        'desc': 'описание',
        'quote': 'цитату'
    }
    
    field_name = field_names.get(field, field)
    
    text = (
        f"✏️ *Введите новое значение для {field_name}:*\n\n"
        f"👤 *Чловек:* {name}\n"
        f"📋 *Поле:* {field_name}\n\n"
    )
    
    if field == 'photo':
        text += (
            "📸 *Как добавить фото:*\n"
            "1. Просто отправьте мне фото\n"
            "2. Я пришлю File ID\n"
            "3. Используйте команду:\n"
            f"`/photo {name.replace(' ', '_')} ВАШ_FILE_ID`\n\n"
            "💡 *Пример:*\n"
            f"`/photo {name.replace(' ', '_')} AgACAgIAAxkBAAIB...`"
        )
    elif field == 'desc':
        text += (
            "📝 *Как добавить описание:*\n"
            "Используйте команду:\n"
            f"`/desc {name.replace(' ', '_')} Ваш текст описания`\n\n"
            "💡 *Пример:*\n"
            f"`/desc {name.replace(' ', '_')} Самый веселый парень в классе`"
        )
    elif field == 'quote':
        text += (
            "💬 *Как добавить цитату:*\n"
            "Используйте команду:\n"
            f"`/quote {name.replace(' ', '_')} Ваш текст цитаты`\n\n"
            "💡 *Пример:*\n"
            f"`/quote {name.replace(' ', '_')} Жизнь прекрасна!`"
        )
    
    markup = types.InlineKeyboardMarkup()
    markup.add(types.InlineKeyboardButton("🔙 Назад", callback_data=f"add_{name.replace(' ', '_')}"))
    
    if hasattr(message, 'message_id'):
        bot.edit_message_text(
            text,
            message.chat.id,
            message.message_id,
            reply_markup=markup,
            parse_mode='Markdown'
        )
    else:
        bot.send_message(message.chat.id, text, reply_markup=markup, parse_mode='Markdown')

# ========= КОМАНДА СТАТИСТИКА =========
@bot.message_handler(commands=['stats'])
@bot.message_handler(func=lambda msg: msg.text == "📊 Статистика")
def stats_command(message):
    """Показать статистику по данным"""
    data = load_data()
    
    total = len(CLASSMATES)
    with_photo = 0
    with_desc = 0
    with_quote = 0
    with_any = 0
    
    for person in CLASSMATES:
        person_data = data.get(person, {})
        
        if person_data.get('photo'):
            with_photo += 1
        if person_data.get('description'):
            with_desc += 1
        if person_data.get('quote'):
            with_quote += 1
        if person_data.get('photo') or person_data.get('description') or person_data.get('quote'):
            with_any += 1
    
    text = (
        f"📊 *Статистика базы данных:*\n\n"
        f"👥 Всего одноклассников: *{total}*\n"
        f"✅ С данными: *{with_any}* ({with_any/total*100:.1f}%)\n"
        f"❌ Без данных: *{total - with_any}*\n\n"
        f"📷 С фото: *{with_photo}*\n"
        f"📝 С описанием: *{with_desc}*\n"
        f"💬 С цитатой: *{with_quote}*\n\n"
        f"🔄 Последнее обновление: {datetime.now().strftime('%d.%m.%Y %H:%M')}"
    )
    
    bot.send_message(message.chat.id, text, parse_mode='Markdown')

# ========= КОМАНДА ПОМОЩЬ =========
@bot.message_handler(commands=['help'])
@bot.message_handler(func=lambda msg: msg.text == "❓ Помощь")
def help_command(message):
    """Показать справку по командам"""
    
    help_text = (
        "📋 *Доступные команды:*\n\n"
        
        "👤 *Просмотр:*\n"
        "`/start` - Главное меню\n"
        "`/list` - Список всех\n"
        "`/view Имя_Фамилия` - Посмотреть человека\n"
        "`/stats` - Статистика\n\n"
        
        "✏️ *Добавление/редактирование:*\n"
        "`/add` - Выбрать кого редактировать\n"
        "`/photo Имя_Фамилия FILE_ID` - Добавить фото\n"
        "`/desc Имя_Фамилия Текст` - Добавить описание\n"
        "`/quote Имя_Фамилия Текст` - Добавить цитату\n\n"
        
        "📸 *Работа с фото:*\n"
        "Просто отправьте фото боту чтобы получить File ID\n"
        "`/fileid` - Инструкция по получению File ID\n\n"
        
        "💡 *Советы:*\n"
        "• Используйте кнопки для навигации\n"
        "• Для пробелов в именах используйте _ (Алымов_Михаил)\n"
        "• Все данные сохраняются автоматически\n"
        "• Команды можно копировать (они в `код-блоке`)"
    )
    
    bot.send_message(message.chat.id, help_text, parse_mode='Markdown')

# ========= ОБРАБОТКА ПРОСТОГО ТЕКСТА =========
@bot.message_handler(func=lambda msg: True)
def handle_text(message):
    """Обработка простого текста (не команд)"""
    if message.text:
        bot.send_message(
            message.chat.id,
            "🤔 Не понял команду. Используйте `/help` для списка команд\n"
            "Или `/start` для главного меню",
            parse_mode='Markdown'
        )

# ========= ЗАПУСК БОТА =========
if __name__ == '__main__':
    print("="*60)
    print("🤖 БОТ ДЛЯ КЛАССА ЗАПУЩЕН!")
    print("="*60)
    
    # ПРОВЕРКА И СОЗДАНИЕ ФАЙЛА ПРИ ЗАПУСКЕ
    print("🔍 Проверка файла данных...")
    
    # Гарантированно создаем файл если его нет
    if not os.path.exists(DATA_FILE):
        print(f"📁 Файл {DATA_FILE} не найден. Создаю...")
        with open(DATA_FILE, 'w', encoding='utf-8') as f:
            json.dump({}, f, ensure_ascii=False, indent=2)
        print(f"✅ Файл {DATA_FILE} создан")
    
    # Проверяем что файл читается
    try:
        with open(DATA_FILE, 'r', encoding='utf-8') as f:
            data = json.load(f)
        print(f"✅ Файл {DATA_FILE} в порядке ({len(data)} записей)")
    except:
        print(f"⚠️ Файл {DATA_FILE} поврежден. Пересоздаю...")
        with open(DATA_FILE, 'w', encoding='utf-8') as f:
            json.dump({}, f, ensure_ascii=False, indent=2)
    
    print(f"Одноклассников: {len(CLASSMATES)}")
    print(f"Файл данных: {DATA_FILE} (существует: {os.path.exists(DATA_FILE)})")
    print(f"Размер файла: {os.path.getsize(DATA_FILE) if os.path.exists(DATA_FILE) else 0} байт")
    print("="*60)
    
    bot.infinity_polling()