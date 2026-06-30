#!/usr/bin/env python3
# White Wolf t.me/j49_c
# channel t.me/bshshshkk

import telebot
import sqlite3
import os
import threading
import time
import random
import tempfile
import shutil
from datetime import datetime
from telebot import types

BOT_TOKEN = os.environ.get('BOT_TOKEN', '8655986661:AAFWXL1eMW98ec0MEJ_sWMyVKAqRxIRUwTA')
DEVELOPER_ID = int(os.environ.get('DEVELOPER_ID', '8559710489'))

bot = telebot.TeleBot(BOT_TOKEN, parse_mode='HTML')

EMOJI_MAP = {
    '✅': '<tg-emoji emoji-id="6258259403200270844">✅</tg-emoji>',
    '☑️': '<tg-emoji emoji-id="4945049066271671758">☑️</tg-emoji>',
    '🔍': '<tg-emoji emoji-id="5965466792527666087">🔍</tg-emoji>',
    '🔎': '<tg-emoji emoji-id="5965466792527666087">🔎</tg-emoji>',
    '👤': '<tg-emoji emoji-id="5373020661574826232">👤</tg-emoji>',
    '📱': '<tg-emoji emoji-id="5834628314731387616">📱</tg-emoji>',
    '💳': '<tg-emoji emoji-id="5447453226498552490">💳</tg-emoji>',
    '🔗': '<tg-emoji emoji-id="5967301267549068409">🔗</tg-emoji>',
    '🎟': '<tg-emoji emoji-id="5785167918027250397">🎟</tg-emoji>',
    '🎟️': '<tg-emoji emoji-id="5785167918027250397">🎟️</tg-emoji>',
    '⚙️': '<tg-emoji emoji-id="5857054220179480029">⚙️</tg-emoji>',
    '➕': '<tg-emoji emoji-id="5857339990123486296">➕</tg-emoji>',
    '📋': '<tg-emoji emoji-id="5803363345113290876">📋</tg-emoji>',
    '🗑': '<tg-emoji emoji-id="5920209833071482745">🗑</tg-emoji>',
    '🗑️': '<tg-emoji emoji-id="5920209833071482745">🗑️</tg-emoji>',
    '❌': '<tg-emoji emoji-id="5796291784539639311">❌</tg-emoji>',
    '🛡': '<tg-emoji emoji-id="5920298756074379058">🛡</tg-emoji>',
    '🛡️': '<tg-emoji emoji-id="5920298756074379058">🛡️</tg-emoji>',
    '👥': '<tg-emoji emoji-id="6001388309853510348">👥</tg-emoji>',
    '🚫': '<tg-emoji emoji-id="5888789252493283486">🚫</tg-emoji>',
    '🔓': '<tg-emoji emoji-id="5998940732545571769">🔓</tg-emoji>',
    '➖': '<tg-emoji emoji-id="5280753674451175517">➖</tg-emoji>',
    '🔄': '<tg-emoji emoji-id="5976831692604709621">🔄</tg-emoji>',
    '💰': '<tg-emoji emoji-id="6037182124916740433">💰</tg-emoji>',
    '🎁': '<tg-emoji emoji-id="5976317950091598658">🎁</tg-emoji>',
    '🔙': '<tg-emoji emoji-id="5253743295141538873">🔙</tg-emoji>',
    '✨': '<tg-emoji emoji-id="5254001839287859496">✨</tg-emoji>',
    '📊': '<tg-emoji emoji-id="5935935761336505948">📊</tg-emoji>',
    '📢': '<tg-emoji emoji-id="5902385465390013835">📢</tg-emoji>',
    '🌐': '<tg-emoji emoji-id="5837128389424585193">🌐</tg-emoji>',
    '🧙': '<tg-emoji emoji-id="5803157577525106419">🧙</tg-emoji>',
    '📡': '<tg-emoji emoji-id="5836811137370297987">📡</tg-emoji>',
    '🌾': '<tg-emoji emoji-id="5981216003810400332">🌾</tg-emoji>',
    '🛠': '<tg-emoji emoji-id="5965466792527666087">🛠</tg-emoji>',
    '🛠️': '<tg-emoji emoji-id="5965466792527666087">🛠️</tg-emoji>',
    '👑': '<tg-emoji emoji-id="5319149831673887746">👑</tg-emoji>',
    '🆕': '<tg-emoji emoji-id="5857339990123486296">🆕</tg-emoji>',
    '📤': '<tg-emoji emoji-id="5920298756074379058">📤</tg-emoji>',
    '📥': '<tg-emoji emoji-id="5920415115328362511">📥</tg-emoji>',
    '📞': '<tg-emoji emoji-id="5373020661574826232">📞</tg-emoji>',
    '🏦': '<tg-emoji emoji-id="5803363345113290876">🏦</tg-emoji>',
    '💎': '<tg-emoji emoji-id="5254001839287859496">💎</tg-emoji>',
    '🔑': '<tg-emoji emoji-id="5785167918027250397">🔑</tg-emoji>',
    '🎫': '<tg-emoji emoji-id="5785167918027250397">🎫</tg-emoji>',
    '📌': '<tg-emoji emoji-id="5920298756074379058">📌</tg-emoji>',
    '📝': '<tg-emoji emoji-id="5314299563761222650">📝</tg-emoji>',
    '📈': '<tg-emoji emoji-id="5935935761336505948">📈</tg-emoji>',
    '📅': '<tg-emoji emoji-id="5314299563761222650">📅</tg-emoji>',
    '📦': '<tg-emoji emoji-id="5881760620117760960">📦</tg-emoji>',
    '🔢': '<tg-emoji emoji-id="5965466792527666087">🔢</tg-emoji>',
    '✏️': '<tg-emoji emoji-id="5314299563761222650">✏️</tg-emoji>',
    '🖨': '<tg-emoji emoji-id="5967617875358258757">🖨</tg-emoji>',
    '🖨️': '<tg-emoji emoji-id="5967617875358258757">🖨️</tg-emoji>',
    '🖼': '<tg-emoji emoji-id="5294079682365384341">🖼</tg-emoji>',
    '🖼️': '<tg-emoji emoji-id="5294079682365384341">🖼️</tg-emoji>',
    '⏳': '<tg-emoji emoji-id="5314299563761222650">⏳</tg-emoji>',
    '⏰': '<tg-emoji emoji-id="5314299563761222650">⏰</tg-emoji>',
    '🎉': '<tg-emoji emoji-id="5254001839287859496">🎉</tg-emoji>',
    '🔹': '<tg-emoji emoji-id="5967301267549068409">🔹</tg-emoji>',
    '⭐': '<tg-emoji emoji-id="5254001839287859496">⭐</tg-emoji>',
    '😎': '<tg-emoji emoji-id="5976308930660276596">😎</tg-emoji>',
    '💗': '<tg-emoji emoji-id="6043941205144771802">💗</tg-emoji>',
    '🎯': '<tg-emoji emoji-id="5965466792527666087">🎯</tg-emoji>',
    '📂': '<tg-emoji emoji-id="5881760620117760960">📂</tg-emoji>',
    '🗂': '<tg-emoji emoji-id="5881760620117760960">🗂</tg-emoji>',
    '🗂️': '<tg-emoji emoji-id="5881760620117760960">🗂️</tg-emoji>',
    '💲': '<tg-emoji emoji-id="6003691769533829755">💲</tg-emoji>',
    '⚠️': '<tg-emoji emoji-id="5999278377104578246">⚠️</tg-emoji>',
    '🔴': '<tg-emoji emoji-id="5999278377104578246">🔴</tg-emoji>',
    '🟢': '<tg-emoji emoji-id="4945049066271671758">🟢</tg-emoji>',
    '🔵': '<tg-emoji emoji-id="5967301267549068409">🔵</tg-emoji>',
    '💬': '<tg-emoji emoji-id="5314299563761222650">💬</tg-emoji>',
    '🧹': '<tg-emoji emoji-id="5920415115328362511">🧹</tg-emoji>',
    '⬆️': '<tg-emoji emoji-id="5920298756074379058">⬆️</tg-emoji>',
    '⬇️': '<tg-emoji emoji-id="5922681088534124293">⬇️</tg-emoji>',
    '🏷': '<tg-emoji emoji-id="5881760620117760960">🏷</tg-emoji>',
    '🏷️': '<tg-emoji emoji-id="5881760620117760960">🏷️</tg-emoji>',
    '📣': '<tg-emoji emoji-id="5902385465390013835">📣</tg-emoji>',
    '🎨': '<tg-emoji emoji-id="5254001839287859496">🎨</tg-emoji>',
}

EMOJI_IDS = [
    "4945049066271671758",
    "5965466792527666087",
    "5373020661574826232",
    "5967507756691757055",
    "5967301267549068409",
    "5785167918027250397",
    "5857054220179480029",
    "5857339990123486296",
    "5881760620117760960",
    "5920209833071482745",
    "5920415115328362511",
    "5920298756074379058",
    "5922681088534124293",
    "6001388309853510348",
    "5999278377104578246",
    "5998940732545571769",
    "6003691769533829755",
    "5280753674451175517",
    "5314299563761222650",
    "6037182124916740433",
    "5976317950091598658",
    "5976831692604709621",
    "5253743295141538873",
    "5254001839287859496",
]

E_STATS    = "5935935761336505948"
E_BCAST    = "5902385465390013835"
E_VODAFONE = "5834628314731387616"
E_WE       = "5837128389424585193"
E_NATERA   = "5316653334688446735"
E_ORANGE   = "5836714629455157161"
E_ETISALAT = "5836811137370297987"
E_TAMWEEN  = "5981216003810400332"
E_ORDERS   = "5907001756369296257"
E_REFERRAL = "5319070993254201336"
E_SUPPORT  = "5316653334688446735"
E_CONFIRM  = "5987615535146210396"
E_CANCEL   = "5330237710655306682"
E_BACK     = "6258259403200270844"

DATABASE_PATH = 'bot_database.db'

SERVICES = {
    'vodafone_data': {
        'name': 'سحب بيانات فودافون',
        'emoji': '📱',
        'price': 35.0,
        'section': 'vodafone',
        'service_code': 'vodafone_data',
        'target_prompt': '📞 أرسل الرقم المستهدف:',
        'quantity_label': 'رقم'
    },
    'vodafone_vip': {
        'name': 'بيانات رقم مميز فودافون',
        'emoji': '💎',
        'price': 45.0,
        'section': 'vodafone',
        'service_code': 'vodafone_vip',
        'target_prompt': '📞 أرسل الرقم المستهدف:',
        'quantity_label': 'رقم'
    },
    'vodafone_ownership': {
        'name': 'سحب ملكية سابقة 010',
        'emoji': '🔑',
        'price': 50.0,
        'section': 'vodafone',
        'service_code': 'vodafone_ownership',
        'target_prompt': '📞 أرسل الرقم المستهدف:',
        'quantity_label': 'رقم'
    },
    'we_cards': {
        'name': 'سحب بطاقات 015',
        'emoji': '🔑',
        'price': 50.0,
        'section': 'we',
        'service_code': 'we_data',
        'target_prompt': '📞 أرسل الرقم القومي المستهدف:',
        'quantity_label': 'رقم'
    },
    'we_data': {
        'name': 'سحب بيانات 015',
        'emoji': '🔑',
        'price': 50.0,
        'section': 'we',
        'service_code': 'we',
        'target_prompt': '📞 أرسل الرقم القومي المستهدف:',
        'quantity_label': 'رقم'
    },
    'we_open_cache_015': {
        'name': 'فتح كاشات 015',
        'emoji': '🔓',
        'price': 50.0,
        'section': 'we',
        'service_code': 'we_open_cache',
        'target_prompt': '📞 أرسل رقم 015 المستهدف:',
        'quantity_label': 'رقم'
    },
    'we_cards_vodafone': {
        'name': 'بطاقات وي - فودافون',
        'emoji': '📱',
        'price': 50.0,
        'section': 'we',
        'service_code': 'we_cards_voda',
        'target_prompt': '📞 أرسل الرقم القومي المستهدف:',
        'quantity_label': 'رقم'
    },
    'we_cards_we': {
        'name': 'بطاقات وي - وي',
        'emoji': '🌐',
        'price': 50.0,
        'section': 'we',
        'service_code': 'we_cards_we',
        'target_prompt': '📞 أرسل الرقم القومي المستهدف:',
        'quantity_label': 'رقم'
    },
    'we_cards_etisalat': {
        'name': 'بطاقات وي - اتصالات',
        'emoji': '📡',
        'price': 50.0,
        'section': 'we',
        'service_code': 'we_cards_etis',
        'target_prompt': '📞 أرسل الرقم القومي المستهدف:',
        'quantity_label': 'رقم'
    },
    'we_cards_orange': {
        'name': 'بطاقات وي - أورنج',
        'emoji': '✨',
        'price': 50.0,
        'section': 'we',
        'service_code': 'we_cards_orange',
        'target_prompt': '📞 أرسل الرقم القومي المستهدف:',
        'quantity_label': 'رقم'
    },
    'we_cards_natera': {
        'name': 'بطاقات وي - نترا',
        'emoji': '🧙',
        'price': 50.0,
        'section': 'we',
        'service_code': 'we_cards_natera',
        'target_prompt': '📞 أرسل الرقم القومي المستهدف:',
        'quantity_label': 'رقم'
    },
    'we_cards_tamween': {
        'name': 'بطاقات وي - تموين',
        'emoji': '🌾',
        'price': 50.0,
        'section': 'we',
        'service_code': 'we_cards_tamween',
        'target_prompt': '📞 أرسل الرقم القومي المستهدف:',
        'quantity_label': 'رقم'
    },
    'natera_numbers': {
        'name': 'أرقام نترا',
        'emoji': '📱',
        'price': 60.0,
        'section': 'natera',
        'service_code': 'natera',
        'target_prompt': '📞 أرسل الرقم القومي المستهدف:',
        'quantity_label': 'رقم قومي'
    },
    'orange_data': {
        'name': 'بيانات أورنج',
        'emoji': '📱',
        'price': 60.0,
        'section': 'orange',
        'service_code': 'orange',
        'target_prompt': '📞 أرسل الرقم المستهدف:',
        'quantity_label': 'رقم قومي'
    },
    'orange_open_cache': {
        'name': 'فتح كاشات أورنج',
        'emoji': '🔓',
        'price': 50.0,
        'section': 'orange',
        'service_code': 'orange_open_cache',
        'target_prompt': '📞 أرسل الرقم المستهدف:',
        'quantity_label': 'رقم'
    },
    'orange_close_cache': {
        'name': 'قفل كاشات أورنج',
        'emoji': '🔑',
        'price': 50.0,
        'section': 'orange',
        'service_code': 'orange_close_cache',
        'target_prompt': '📞 أرسل الرقم المستهدف:',
        'quantity_label': 'رقم'
    },
    'etisalat_data': {
        'name': 'سحب بيانات اتصالات',
        'emoji': '📱',
        'price': 35.0,
        'section': 'etisalat',
        'service_code': 'Etisalat_data',
        'target_prompt': '📞 أرسل الرقم المستهدف:',
        'quantity_label': 'رقم'
    },
    'tamween': {
        'name': 'سحب بيانات تموين',
        'emoji': '🔑',
        'price': 50.0,
        'section': 'tamween',
        'service_code': 'tamween',
        'target_prompt': '📞 أرسل الرقم القومي المستهدف:',
        'quantity_label': 'رقم'
    },
}

SECTION_ARABIC_NAMES = {
    'vodafone': 'فودافون',
    'we': 'وي',
    'natera': 'النترا',
    'orange': 'أورنج',
    'etisalat': 'اتصالات',
    'tamween': 'تموين',
}

DEFAULT_SETTINGS = {
    'welcome_text': (
        '👑 مرحباً بك في بوت سحب البيانات\n\n'
        'القوانين:\n'
        '1. لا تكرر إرسال الطلب.\n'
        '2. أرسل الطلب بالمتطلبات المطلوبة.\n'
        '3. لا ترسل اسم/رقم المحفظة.\n'
        '4. لا تستعجل الطلب.\n'
        '5. للاستفسارات، استخدم الدعم الفني.\n\n'
        'طريقة الاستخدام:\n'
        '1. أرسل صورة الإيصال.\n'
        '2. أرسل رقم المحفظة المحول منها.\n'
        '3. أرسل اسم المحفظة.\n'
        '4. أرسل الرقم المستهدف.\n\n'
        'انتظر قليلاً 😎'
    ),
    'welcome_image': '',
    'support_username': '@support',
    'global_transfer_num': '01214691014',
    'trust_channel_id': '',
}

QUICK_REPLIES = [
    "✅ تم استلام طلبك وسيتم معالجته قريباً.",
    "⏳ طلبك قيد المراجعة، سيتم الرد خلال ساعات.",
    "❌ تم رفض الطلب بسبب عدم تطابق البيانات، يرجى إعادة الإرسال بشكل صحيح.",
    "💳 يرجى إرسال صورة الإيصال بوضوح.",
    "📞 تواصل مع الدعم الفني للمساعدة.",
]

def apply_emoji_formatting(text: str) -> str:
    if not text:
        return text
    for ch, repl in EMOJI_MAP.items():
        text = text.replace(ch, repl)
    return text

def wrap_in_blockquote(text: str) -> str:
    return f"<blockquote>{apply_emoji_formatting(str(text))}</blockquote>"

orig_send_msg   = bot.send_message
orig_send_photo = bot.send_photo
orig_edit_text  = bot.edit_message_text
orig_edit_cap   = bot.edit_message_caption

def send_wrapped_message(chat_id, text, **kwargs):
    kwargs.setdefault('parse_mode', 'HTML')
    return orig_send_msg(chat_id, wrap_in_blockquote(text), **kwargs)

def send_wrapped_photo(chat_id, photo, caption=None, **kwargs):
    kwargs.setdefault('parse_mode', 'HTML')
    return orig_send_photo(chat_id, photo, caption=wrap_in_blockquote(caption) if caption else None, **kwargs)

def edit_wrapped_text(text, chat_id=None, message_id=None, **kwargs):
    kwargs.setdefault('parse_mode', 'HTML')
    return orig_edit_text(wrap_in_blockquote(text), chat_id=chat_id, message_id=message_id, **kwargs)

def edit_wrapped_caption(chat_id=None, message_id=None, caption=None, **kwargs):
    kwargs.setdefault('parse_mode', 'HTML')
    return orig_edit_cap(chat_id=chat_id, message_id=message_id, caption=wrap_in_blockquote(caption) if caption else None, **kwargs)

bot.send_message         = send_wrapped_message
bot.send_photo           = send_wrapped_photo
bot.edit_message_text    = edit_wrapped_text
bot.edit_message_caption = edit_wrapped_caption

def get_db_connection():
    conn = sqlite3.connect(DATABASE_PATH, check_same_thread=False)
    conn.row_factory = sqlite3.Row
    return conn

def init_database():
    conn = get_db_connection()
    c = conn.cursor()

    c.execute('''CREATE TABLE IF NOT EXISTS users (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        user_id INTEGER UNIQUE,
        username TEXT,
        first_name TEXT,
        joined_at TEXT DEFAULT CURRENT_TIMESTAMP,
        referred_by INTEGER DEFAULT NULL,
        is_banned INTEGER DEFAULT 0
    )''')

    c.execute('''CREATE TABLE IF NOT EXISTS orders (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        user_id INTEGER,
        service_key TEXT,
        service_name TEXT,
        service_code TEXT,
        quantity INTEGER,
        price REAL,
        wallet_num TEXT,
        wallet_name TEXT,
        target_num TEXT,
        receipt_file_id TEXT,
        status TEXT DEFAULT 'pending',
        created_at TEXT DEFAULT CURRENT_TIMESTAMP,
        section_order_id INTEGER DEFAULT 1
    )''')

    c.execute('''CREATE TABLE IF NOT EXISTS tickets (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        user_id INTEGER,
        ticket_type TEXT,
        message TEXT,
        status TEXT DEFAULT 'open',
        created_at TEXT DEFAULT CURRENT_TIMESTAMP
    )''')

    c.execute('''CREATE TABLE IF NOT EXISTS ticket_photos (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        ticket_id INTEGER,
        file_id TEXT
    )''')

    c.execute('''CREATE TABLE IF NOT EXISTS settings (
        key TEXT PRIMARY KEY,
        value TEXT
    )''')

    c.execute('''CREATE TABLE IF NOT EXISTS subscriptions (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        channel_id TEXT,
        channel_name TEXT,
        sub_type TEXT DEFAULT 'telegram'
    )''')

    c.execute('''CREATE TABLE IF NOT EXISTS admins (
        user_id INTEGER PRIMARY KEY,
        username TEXT,
        admin_type TEXT DEFAULT 'full',
        added_at TEXT DEFAULT CURRENT_TIMESTAMP
    )''')

    c.execute('''CREATE TABLE IF NOT EXISTS section_admins (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        user_id INTEGER,
        username TEXT,
        section TEXT,
        added_at TEXT DEFAULT CURRENT_TIMESTAMP
    )''')

    try:
        c.execute('ALTER TABLE users ADD COLUMN captcha_passed INTEGER DEFAULT 0')
    except Exception:
        pass

    try:
        c.execute("ALTER TABLE orders ADD COLUMN section TEXT DEFAULT ''")
    except Exception:
        pass

    c.execute('''CREATE TABLE IF NOT EXISTS service_prices (
        service_key TEXT PRIMARY KEY,
        price REAL
    )''')

    c.execute('''CREATE TABLE IF NOT EXISTS dynamic_sections (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        section_name TEXT,
        welcome_text TEXT DEFAULT '',
        position TEXT DEFAULT 'after',
        is_locked INTEGER DEFAULT 0,
        color TEXT DEFAULT 'none',
        created_at TEXT DEFAULT CURRENT_TIMESTAMP
    )''')

    c.execute('''CREATE TABLE IF NOT EXISTS dynamic_buttons (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        section_id INTEGER,
        button_name TEXT,
        service_price REAL DEFAULT 0,
        transfer_num TEXT DEFAULT '',
        service_code TEXT DEFAULT '',
        welcome_text TEXT DEFAULT '',
        is_locked INTEGER DEFAULT 0,
        color TEXT DEFAULT 'none'
    )''')

    conn.commit()

    for key, value in DEFAULT_SETTINGS.items():
        c.execute('INSERT OR IGNORE INTO settings (key, value) VALUES (?, ?)', (key, value))

    c.execute('INSERT OR IGNORE INTO admins (user_id, username) VALUES (?, ?)', (DEVELOPER_ID, 'developer'))

    conn.commit()
    conn.close()

def get_setting(key, default=''):
    conn = get_db_connection()
    c = conn.cursor()
    c.execute('SELECT value FROM settings WHERE key = ?', (key,))
    row = c.fetchone()
    conn.close()
    return row['value'] if row else default

def set_setting(key, value):
    conn = get_db_connection()
    c = conn.cursor()
    c.execute('INSERT OR REPLACE INTO settings (key, value) VALUES (?, ?)', (key, str(value)))
    conn.commit()
    conn.close()

def is_developer(user_id):
    return user_id == DEVELOPER_ID

def is_admin(user_id):
    if user_id == DEVELOPER_ID:
        return True
    conn = get_db_connection()
    c = conn.cursor()
    c.execute('SELECT user_id FROM admins WHERE user_id = ?', (user_id,))
    row = c.fetchone()
    conn.close()
    return row is not None

def get_user_sections(user_id):
    if is_admin(user_id):
        return []
    conn = get_db_connection()
    c = conn.cursor()
    c.execute('SELECT DISTINCT section FROM section_admins WHERE user_id = ?', (user_id,))
    rows = c.fetchall()
    conn.close()
    return [r['section'] for r in rows]

def is_section_admin_any(user_id):
    if is_admin(user_id):
        return False
    return len(get_user_sections(user_id)) > 0

def is_section_admin(user_id, section):
    if is_admin(user_id):
        return True
    conn = get_db_connection()
    c = conn.cursor()
    c.execute('SELECT id FROM section_admins WHERE user_id = ? AND section = ?', (user_id, section))
    row = c.fetchone()
    conn.close()
    return row is not None

def has_passed_captcha(user_id):
    conn = get_db_connection()
    c = conn.cursor()
    c.execute('SELECT captcha_passed FROM users WHERE user_id = ?', (user_id,))
    row = c.fetchone()
    conn.close()
    return row and row['captcha_passed'] == 1

def mark_captcha_passed(user_id):
    conn = get_db_connection()
    conn.execute('UPDATE users SET captcha_passed = 1 WHERE user_id = ?', (user_id,))
    conn.commit()
    conn.close()

def get_service_price(service_key):
    conn = get_db_connection()
    c = conn.cursor()
    c.execute('SELECT price FROM service_prices WHERE service_key = ?', (service_key,))
    row = c.fetchone()
    conn.close()
    if row:
        return row['price']
    return SERVICES.get(service_key, {}).get('price', 0)

def get_user_info(user_id):
    conn = get_db_connection()
    c = conn.cursor()
    c.execute('SELECT * FROM users WHERE user_id = ?', (user_id,))
    row = c.fetchone()
    order_count = c.execute('SELECT COUNT(*) as cnt FROM orders WHERE user_id = ?', (user_id,)).fetchone()
    conn.close()
    return row, order_count['cnt'] if order_count else 0

def get_banned_users():
    conn = get_db_connection()
    c = conn.cursor()
    c.execute('SELECT user_id, username, first_name FROM users WHERE is_banned = 1')
    rows = c.fetchall()
    conn.close()
    return rows

def check_user_banned(user_id):
    conn = get_db_connection()
    c = conn.cursor()
    c.execute('SELECT is_banned FROM users WHERE user_id = ?', (user_id,))
    row = c.fetchone()
    conn.close()
    return row and row['is_banned'] == 1

def add_user(user_id, username, first_name, referred_by=None):
    conn = get_db_connection()
    c = conn.cursor()
    c.execute('SELECT user_id FROM users WHERE user_id = ?', (user_id,))
    existing = c.fetchone()
    is_new = existing is None
    if is_new:
        c.execute(
            'INSERT OR IGNORE INTO users (user_id, username, first_name, referred_by) VALUES (?, ?, ?, ?)',
            (user_id, username or '', first_name or '', referred_by)
        )
        conn.commit()
    conn.close()
    return is_new

def get_user_count():
    conn = get_db_connection()
    c = conn.cursor()
    c.execute('SELECT COUNT(*) as cnt FROM users')
    row = c.fetchone()
    conn.close()
    return row['cnt']

def get_subscriptions():
    conn = get_db_connection()
    c = conn.cursor()
    c.execute('SELECT * FROM subscriptions')
    rows = c.fetchall()
    conn.close()
    return rows

def check_subscription(user_id):
    subs = get_subscriptions()
    if not subs:
        return True, []
    not_subscribed = []
    for sub in subs:
        if sub['sub_type'] == 'telegram':
            try:
                member = bot.get_chat_member(sub['channel_id'], user_id)
                if member.status in ['left', 'kicked']:
                    not_subscribed.append(sub)
            except Exception:
                pass
    return len(not_subscribed) == 0, not_subscribed

def get_section_order_id(service_code):
    conn = get_db_connection()
    c = conn.cursor()
    c.execute('SELECT COUNT(*) as cnt FROM orders WHERE service_code = ?', (service_code,))
    row = c.fetchone()
    conn.close()
    return row['cnt'] + 1

def save_order(user_id, service_key, service_name, service_code, quantity, price, wallet_num, wallet_name, target_num, receipt_file_id, section=''):
    conn = get_db_connection()
    c = conn.cursor()
    section_id = get_section_order_id(service_code)
    c.execute(
        '''INSERT INTO orders
           (user_id, service_key, service_name, service_code, quantity, price,
            wallet_num, wallet_name, target_num, receipt_file_id, section_order_id, section)
           VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)''',
        (user_id, service_key, service_name, service_code, quantity, price,
         wallet_num, wallet_name, target_num, receipt_file_id, section_id, section)
    )
    order_id = c.lastrowid
    conn.commit()
    conn.close()
    return order_id, section_id

def get_pending_orders_by_section():
    conn = get_db_connection()
    c = conn.cursor()
    c.execute("SELECT service_code, COUNT(*) as cnt FROM orders WHERE status='pending' GROUP BY service_code")
    rows = c.fetchall()
    conn.close()
    return {row['service_code']: row['cnt'] for row in rows}

def get_all_orders_count():
    conn = get_db_connection()
    c = conn.cursor()
    c.execute('SELECT COUNT(*) as cnt FROM orders')
    row = c.fetchone()
    conn.close()
    return row['cnt']

def get_accepted_orders_count():
    conn = get_db_connection()
    c = conn.cursor()
    c.execute("SELECT COUNT(*) as cnt FROM orders WHERE status='accepted'")
    row = c.fetchone()
    conn.close()
    return row['cnt']

def get_referral_count(user_id):
    conn = get_db_connection()
    c = conn.cursor()
    c.execute('SELECT COUNT(*) as cnt FROM users WHERE referred_by = ?', (user_id,))
    row = c.fetchone()
    conn.close()
    return row['cnt']

def get_daily_income(date_str=None):
    if not date_str:
        date_str = datetime.now().strftime('%Y-%m-%d')
    conn = get_db_connection()
    row = conn.execute(
        "SELECT COALESCE(SUM(price),0) as total FROM orders WHERE status='accepted' AND created_at LIKE ?",
        (f'{date_str}%',)
    ).fetchone()
    conn.close()
    return row['total']

def get_monthly_income(year_month=None):
    if not year_month:
        year_month = datetime.now().strftime('%Y-%m')
    conn = get_db_connection()
    row = conn.execute(
        "SELECT COALESCE(SUM(price),0) as total FROM orders WHERE status='accepted' AND created_at LIKE ?",
        (f'{year_month}%',)
    ).fetchone()
    conn.close()
    return row['total']

def get_top_services(limit=5):
    conn = get_db_connection()
    rows = conn.execute(
        "SELECT service_name, COUNT(*) as cnt FROM orders GROUP BY service_name ORDER BY cnt DESC LIMIT ?",
        (limit,)
    ).fetchall()
    conn.close()
    return rows

def get_rejection_rate():
    conn = get_db_connection()
    total = conn.execute("SELECT COUNT(*) as c FROM orders WHERE status IN ('accepted','rejected')").fetchone()['c']
    rejected = conn.execute("SELECT COUNT(*) as c FROM orders WHERE status='rejected'").fetchone()['c']
    conn.close()
    if total == 0:
        return 0.0
    return round((rejected / total) * 100, 1)

def get_today_orders_count():
    today = datetime.now().strftime('%Y-%m-%d')
    conn = get_db_connection()
    row = conn.execute(
        "SELECT COUNT(*) as c FROM orders WHERE created_at LIKE ?", (f'{today}%',)
    ).fetchone()
    conn.close()
    return row['c']

def get_new_users_today():
    today = datetime.now().strftime('%Y-%m-%d')
    conn = get_db_connection()
    row = conn.execute(
        "SELECT COUNT(*) as c FROM users WHERE joined_at LIKE ?", (f'{today}%',)
    ).fetchone()
    conn.close()
    return row['c']

def search_orders_advanced(query):
    conn = get_db_connection()
    rows = conn.execute(
        "SELECT * FROM orders WHERE target_num LIKE ? OR wallet_num LIKE ? ORDER BY id DESC LIMIT 10",
        (f'%{query}%', f'%{query}%')
    ).fetchall()
    conn.close()
    return rows

def get_orders_by_date(date_str):
    conn = get_db_connection()
    rows = conn.execute(
        "SELECT * FROM orders WHERE created_at LIKE ? ORDER BY id DESC LIMIT 30",
        (f'{date_str}%',)
    ).fetchall()
    conn.close()
    return rows

def add_order_note(order_id, note, admin_id):
    conn = get_db_connection()
    existing = conn.execute("SELECT value FROM settings WHERE key=?", (f'note_order_{order_id}',)).fetchone()
    now_str = datetime.now().strftime('%Y-%m-%d %H:%M')
    new_note = f"[{now_str} | {admin_id}]: {note}"
    if existing and existing['value']:
        new_note = existing['value'] + '\n' + new_note
    conn.execute("INSERT OR REPLACE INTO settings (key,value) VALUES (?,?)",
                 (f'note_order_{order_id}', new_note))
    conn.commit()
    conn.close()

def get_order_notes(order_id):
    conn = get_db_connection()
    row = conn.execute("SELECT value FROM settings WHERE key=?", (f'note_order_{order_id}',)).fetchone()
    conn.close()
    return row['value'] if row and row['value'] else None

def is_maintenance_mode():
    return get_setting('maintenance_mode', '0') == '1'

def get_maintenance_msg():
    return get_setting('maintenance_msg', '🛠️ البوت في وضع الصيانة حالياً. سيعود قريباً.')

def get_top_users(limit=10):
    conn = get_db_connection()
    rows = conn.execute(
        "SELECT user_id, COUNT(*) as cnt, COALESCE(SUM(price),0) as total "
        "FROM orders WHERE status='accepted' GROUP BY user_id ORDER BY cnt DESC LIMIT ?",
        (limit,)
    ).fetchall()
    conn.close()
    return rows

def get_section_stats():
    conn = get_db_connection()
    rows = conn.execute(
        "SELECT service_key AS section_name, COUNT(*) as cnt, COALESCE(SUM(price),0) as total "
        "FROM orders WHERE status='accepted' GROUP BY service_key ORDER BY cnt DESC"
    ).fetchall()
    conn.close()
    return rows

def get_recent_users(limit=10):
    conn = get_db_connection()
    rows = conn.execute(
        "SELECT user_id, username, first_name, joined_at FROM users ORDER BY id DESC LIMIT ?",
        (limit,)
    ).fetchall()
    conn.close()
    return rows

def get_user_by_username(username):
    conn = get_db_connection()
    uname = username.lstrip('@').strip()
    row = conn.execute(
        "SELECT * FROM users WHERE username LIKE ?", (f'%{uname}%',)
    ).fetchone()
    conn.close()
    return row

def get_daily_order_limit():
    return int(get_setting('daily_order_limit', '0'))

def get_user_daily_orders(user_id):
    today = datetime.now().strftime('%Y-%m-%d')
    conn = get_db_connection()
    row = conn.execute(
        "SELECT COUNT(*) as c FROM orders WHERE user_id=? AND created_at LIKE ?",
        (user_id, f'{today}%')
    ).fetchone()
    conn.close()
    return row['c']

def get_announcement():
    return get_setting('bot_announcement', '')

def set_announcement(text):
    set_setting('bot_announcement', text)

def clear_announcement():
    set_setting('bot_announcement', '')

def get_section_income_summary():
    month = datetime.now().strftime('%Y-%m')
    conn = get_db_connection()
    rows = conn.execute(
        "SELECT service_key AS section_name, COUNT(*) as cnt, COALESCE(SUM(price),0) as total "
        "FROM orders WHERE status='accepted' AND created_at LIKE ? "
        "GROUP BY service_key ORDER BY total DESC",
        (f'{month}%',)
    ).fetchall()
    conn.close()
    return rows

def delete_order_by_id(order_id):
    conn = get_db_connection()
    conn.execute("DELETE FROM orders WHERE id=?", (order_id,))
    conn.commit()
    conn.close()

def get_users_by_join_date(date_str):
    conn = get_db_connection()
    row = conn.execute(
        "SELECT COUNT(*) as c FROM users WHERE joined_at LIKE ?",
        (f'{date_str}%',)
    ).fetchone()
    conn.close()
    return row['c']

def get_weekly_income():
    from datetime import timedelta
    week_ago = (datetime.now() - timedelta(days=7)).strftime('%Y-%m-%d')
    conn = get_db_connection()
    row = conn.execute(
        "SELECT COALESCE(SUM(price),0) as total FROM orders "
        "WHERE status='accepted' AND created_at >= ?",
        (week_ago,)
    ).fetchone()
    conn.close()
    return row['total']

def get_orders_pending_count():
    conn = get_db_connection()
    row = conn.execute("SELECT COUNT(*) as c FROM orders WHERE status='pending'").fetchone()
    conn.close()
    return row['c']

def get_section_image(section_key):
    section_img = get_setting(f'image_{section_key}', '')
    if section_img:
        return section_img
    return get_setting('welcome_image', 'https://j.top4top.io/p_3793scp9c0.png')

def post_delivery_to_trust_channel(order_row, client_name, rating_emoji=''):
    trust_channel = get_setting('trust_channel_id', '')
    if not trust_channel:
        return
    now = datetime.now()
    date_str = now.strftime('%Y-%m-%d')
    day_names = {0: 'الاثنين', 1: 'الثلاثاء', 2: 'الأربعاء',
                 3: 'الخميس', 4: 'الجمعة', 5: 'السبت', 6: 'الأحد'}
    day_str = day_names.get(now.weekday(), date_str)
    time_str = now.strftime('%I:%M %p').replace('AM', 'ص').replace('PM', 'م')
    service_name = order_row['service_name'] if order_row['service_name'] else order_row['service_code']
    try:
        me = bot.get_me()
        dev_tag = f"@{me.username}" if me.username else me.first_name
    except Exception:
        dev_tag = 'المطور'
    rating_line = f"⭐ تقييم العميل: {rating_emoji}\n" if rating_emoji else ''
    msg = (
        "✅ <b>تم تسليم الطلب</b> ✅\n\n"
        f"👤 الخدمة: {service_name}\n"
        f"👤 اسم العميل: {client_name}\n"
        f"🕐 التاريخ: {date_str}\n"
        f"اليوم: {day_str}\n"
        f"الوقت: {time_str}\n"
        f"{rating_line}\n"
        f"{dev_tag}"
    )
    section_key = order_row['service_code'].lower().replace('_data', '').split('_')[0]
    image_url = get_setting(f'image_{section_key}', '') or get_setting('welcome_image', '')
    try:
        if image_url:
            bot.send_photo(trust_channel, image_url, caption=msg, parse_mode='HTML')
        else:
            bot.send_message(trust_channel, msg, parse_mode='HTML')
    except Exception:
        try:
            bot.send_message(trust_channel, msg, parse_mode='HTML')
        except Exception:
            pass

def post_to_trust_channel(order_row, client_name, rating_emoji):
    trust_channel = get_setting('trust_channel_id', '')
    if not trust_channel:
        return
    now = datetime.now()
    date_str = now.strftime('%Y-%m-%d')
    time_str = now.strftime('%I:%M %p').replace('AM', 'ص').replace('PM', 'م')
    service_name = order_row['service_name'] if order_row['service_name'] else order_row['service_code']
    msg = (
        "✅ <b>تم تسليم طلب جديد</b>\n\n"
        "<blockquote>"
        f"🔹 الخدمة: «{service_name}»\n"
        f"🔹 اسم العميل: «{client_name}»\n"
        f"🔹 التاريخ: «{date_str}»\n"
        f"🔹 التقييم: {rating_emoji}"
        "</blockquote>"
    )
    section_key = order_row['service_code'].lower().replace('_data', '').replace('etisalat_data', 'etisalat')
    image_url = get_setting(f'image_{section_key}', '') or get_setting('welcome_image', '')
    try:
        if image_url:
            bot.send_photo(trust_channel, image_url, caption=msg, parse_mode='HTML')
        else:
            bot.send_message(trust_channel, msg, parse_mode='HTML')
    except Exception:
        try:
            bot.send_message(trust_channel, msg, parse_mode='HTML')
        except Exception:
            pass

def get_last_referral(user_id):
    conn = get_db_connection()
    c = conn.cursor()
    c.execute('SELECT joined_at FROM users WHERE referred_by = ? ORDER BY joined_at DESC LIMIT 1', (user_id,))
    row = c.fetchone()
    conn.close()
    return row['joined_at'] if row else 'لا يوجد'

def get_transfer_num(section):
    defaults = {
        'vodafone': '01214691014',
        'we': '01214691014',
        'etisalat': '01214691014',
        'tamween': '01214691014',
        'natera': '01559376830',
        'orange': '01559376830',
    }
    return get_setting(f'cash_{section}', defaults.get(section, '01214691014'))

def get_section_admins_for_section(section):
    conn = get_db_connection()
    c = conn.cursor()
    c.execute('SELECT user_id FROM section_admins WHERE section = ?', (section,))
    rows = c.fetchall()
    conn.close()
    return [r['user_id'] for r in rows]

def get_pending_orders_for_sections(sections):
    if not sections:
        return []
    conn = get_db_connection()
    placeholders = ','.join('?' * len(sections))
    rows = conn.execute(
        f"SELECT * FROM orders WHERE status='pending' AND section IN ({placeholders}) ORDER BY id DESC",
        sections
    ).fetchall()
    conn.close()
    return rows

def section_admin_order_markup(order_id):
    markup = types.InlineKeyboardMarkup()
    markup.add(
        types.InlineKeyboardButton("✅ قبول الطلب", callback_data=f"sec_accept_{order_id}",
            style='success', icon_custom_emoji_id=E_CONFIRM),
        types.InlineKeyboardButton("❌ رفض الطلب", callback_data=f"sec_reject_{order_id}",
            style='danger', icon_custom_emoji_id=E_CANCEL)
    )
    markup.add(
        types.InlineKeyboardButton("📦 تسليم الطلب", callback_data=f"sec_deliver_{order_id}",
            style='primary', icon_custom_emoji_id=EMOJI_IDS[10])
    )
    return markup

FULL_ADMIN_ALLOWED_EXACT = {
    'admin_change_cash', 'admin_stats', 'admin_users', 'admin_pending',
    'admin_toggle_sections', 'admin_ban', 'admin_unban', 'admin_banned_list',
    'admin_broadcast', 'admin_msg_user', 'admin_search_user',
    'admin_change_price', 'admin_accepted_orders', 'admin_view_order',
    'section_admin', 'back_main', 'noop', 'check_subscription',
    'admin_detailed_stats', 'admin_quick_replies', 'admin_advanced_search',
    'admin_export_orders', 'admin_date_filter', 'admin_maintenance_toggle',
    'admin_order_notes', 'admin_pending_alert_settings',
    'admin_top_users', 'admin_section_stats', 'admin_recent_users',
    'admin_search_username', 'admin_announcement', 'admin_announcement_set',
    'admin_announcement_clear', 'admin_daily_limit', 'admin_daily_limit_custom',
    'admin_db_backup', 'admin_delete_order',
    'admin_maintenance_activate_now', 'admin_maintenance_custom_msg',
    'admin_pending_alert_custom',
}
FULL_ADMIN_ALLOWED_PREFIXES = (
    'admin_change_cash_sec_', 'admin_set_price_', 'admin_toggle_sec_',
    'admin_quick_ban_', 'admin_quick_unban_', 'admin_quick_msg_',
    'admin_view_pending_section_', 'admin_show_receipt_',
    'dev_accept_', 'dev_reject_', 'dev_reply_', 'dev_rate_', 'dev_accept_nopost_',
    'admin_note_order_', 'admin_qr_send_', 'admin_filter_date_',
    'admin_set_alert_threshold_', 'admin_export_section_',
    'admin_set_daily_limit_', 'admin_confirm_delete_', 'admin_qr_pick_',
)

SECTION_ADMIN_ALLOWED_EXACT = {
    'section_admin', 'back_main', 'noop', 'check_subscription',
    'admin_change_cash', 'admin_change_price',
    'sec_admin_pending',
}
SECTION_ADMIN_ALLOWED_PREFIXES = (
    'admin_change_cash_sec_', 'admin_set_price_',
    'sec_accept_', 'sec_reject_', 'sec_deliver_',
    'admin_show_receipt_',
)

def section_admin_can(data):
    if data in SECTION_ADMIN_ALLOWED_EXACT:
        return True
    for prefix in SECTION_ADMIN_ALLOWED_PREFIXES:
        if data.startswith(prefix):
            return True
    return False

def full_admin_can(data):
    if data in FULL_ADMIN_ALLOWED_EXACT:
        return True
    for prefix in FULL_ADMIN_ALLOWED_PREFIXES:
        if data.startswith(prefix):
            return True
    return False

user_states = {}
captcha_data = {}
countdown_timers = {}

def set_state(user_id, state, **data):
    if user_id not in user_states:
        user_states[user_id] = {'state': state, 'data': {}}
    else:
        user_states[user_id]['state'] = state
    user_states[user_id]['data'].update(data)

def get_state(user_id):
    return user_states.get(user_id, {}).get('state', 'idle')

def get_data(user_id, key, default=None):
    return user_states.get(user_id, {}).get('data', {}).get(key, default)

def clear_state(user_id):
    user_states.pop(user_id, None)

def cancel_countdown(user_id):
    if user_id in countdown_timers:
        try:
            countdown_timers[user_id].cancel()
        except Exception:
            pass
        countdown_timers.pop(user_id, None)

def start_countdown(chat_id, user_id, message_id, has_photo, order_data):
    def update_timer(remaining):
        if user_id not in countdown_timers:
            return
        if get_state(user_id) != 'await_confirm':
            countdown_timers.pop(user_id, None)
            return
        if remaining <= 0:
            countdown_timers.pop(user_id, None)
            expired_text = "⏰ انتهى الوقت! تم إرسال طلبك تلقائياً للمراجعة."
            try:
                if has_photo:
                    bot.edit_message_caption(chat_id, message_id, caption=expired_text)
                else:
                    bot.edit_message_text(expired_text, chat_id, message_id)
            except Exception:
                pass
            notify_developer_order(chat_id, user_id, order_data)
            clear_state(user_id)
            return

        secs = remaining % 60
        timer_text = f"⏱ 00:{secs:02d}"
        markup = types.InlineKeyboardMarkup()
        markup.add(types.InlineKeyboardButton(timer_text, callback_data="noop",
            style='primary', icon_custom_emoji_id=EMOJI_IDS[19]))
        markup.add(
            types.InlineKeyboardButton("✅ تأكيد", callback_data=f"confirm_order_{order_data['service_key']}",
                style='success', icon_custom_emoji_id=E_CONFIRM),
            types.InlineKeyboardButton("❌ رفض الطلب", callback_data="cancel_order",
                style='danger', icon_custom_emoji_id=E_CANCEL)
        )
        try:
            bot.edit_message_reply_markup(chat_id, message_id, reply_markup=markup)
        except Exception:
            pass

        t = threading.Timer(1, update_timer, args=[remaining - 1])
        countdown_timers[user_id] = t
        t.start()

    t = threading.Timer(1, update_timer, args=[58])
    countdown_timers[user_id] = t
    t.start()

def notify_developer_order(chat_id, user_id, order_data):
    service = order_data['service']
    order_id = order_data['order_id']
    section_id = order_data['section_id']

    pending_map = get_pending_orders_by_section()
    total_pending = sum(pending_map.values())
    threshold = int(get_setting('pending_alert_threshold', '10'))
    if total_pending >= threshold:
        try:
            alert_text = (
                f"⚠️ <b>تنبيه: الطلبات المعلقة وصلت {total_pending} طلب!</b>\n\n"
                f"الحد المضبوط: {threshold} طلب\n"
                f"يرجى مراجعة الطلبات المعلقة."
            )
            bot.send_message(DEVELOPER_ID, alert_text, parse_mode='HTML')
        except Exception:
            pass

    text = (
        f"🆕 <b>طلب جديد</b>\n\n"
        f"👤 المستخدم: <a href='tg://user?id={user_id}'>{user_id}</a>\n"
        f"📋 رقم الطلب: #{order_id}\n"
        f"📋 رقم الطلب في القسم: #{section_id}\n"
        f"📱 الخدمة: {service['service_code']}\n"
        f"📱 اسم الخدمة: {service['name']}\n"
        f"🔢 العدد: {order_data['quantity']}\n"
        f"📱 رقم المحفظة: {order_data['wallet_num']}\n"
        f"🏦 اسم المحفظة: {order_data['wallet_name']}\n"
        f"📞 الرقم المستهدف: {order_data['target_num']}\n"
        f"💰 المبلغ: {order_data['price']} جنيه"
    )
    markup = developer_order_markup(order_id)

    targets = [DEVELOPER_ID]
    section = service.get('section', '')
    if section:
        sec_admin_ids = get_section_admins_for_section(section)
        for sa_id in sec_admin_ids:
            if sa_id not in targets:
                targets.append(sa_id)

    for target in targets:
        try:
            bot.send_photo(target, order_data['receipt_file_id'],
                           caption=text, reply_markup=markup, parse_mode='HTML')
        except Exception:
            try:
                bot.send_message(target, text, reply_markup=markup, parse_mode='HTML')
            except Exception:
                pass

def developer_order_markup(order_id):
    markup = types.InlineKeyboardMarkup()
    markup.add(
        types.InlineKeyboardButton("✅ قبول", callback_data=f"dev_accept_{order_id}",
            style='success', icon_custom_emoji_id=E_CONFIRM),
        types.InlineKeyboardButton("❌ رفض", callback_data=f"dev_reject_{order_id}",
            style='danger', icon_custom_emoji_id=E_CANCEL)
    )
    markup.add(types.InlineKeyboardButton("💬 إرسال رسالة", callback_data=f"dev_reply_{order_id}",
        style='primary', icon_custom_emoji_id=EMOJI_IDS[5]))
    return markup

def developer_ticket_markup(ticket_id):
    markup = types.InlineKeyboardMarkup()
    markup.add(types.InlineKeyboardButton("💬 رد على التذكرة", callback_data=f"dev_ticket_reply_{ticket_id}",
        style='primary', icon_custom_emoji_id=EMOJI_IDS[5]))
    return markup

def subscription_markup(not_subscribed):
    markup = types.InlineKeyboardMarkup()
    for sub in not_subscribed:
        if sub['sub_type'] == 'telegram':
            cid = sub['channel_id']
            url = f"https://t.me/{cid.lstrip('@')}"
        else:
            url = sub['channel_id']
        markup.add(types.InlineKeyboardButton(
            f"📢 اشترك في {sub['channel_name']}", url=url))
    markup.add(types.InlineKeyboardButton(
        "✅ تحققت من الاشتراك", callback_data="check_subscription",
        style='success', icon_custom_emoji_id=EMOJI_IDS[0]))
    return markup

def main_menu_markup(user_id):
    markup = types.InlineKeyboardMarkup()
    markup.add(
        types.InlineKeyboardButton("قسم فودافون", callback_data="section_vodafone",
            style='primary', icon_custom_emoji_id=E_VODAFONE),
        types.InlineKeyboardButton("قسم وي", callback_data="section_we",
            style='primary', icon_custom_emoji_id=E_WE)
    )
    markup.add(
        types.InlineKeyboardButton("قسم نترا", callback_data="section_natera",
            style='success', icon_custom_emoji_id=E_NATERA),
        types.InlineKeyboardButton("قسم أورنج", callback_data="section_orange",
            style='success', icon_custom_emoji_id=E_ORANGE)
    )
    markup.add(
        types.InlineKeyboardButton("قسم اتصالات", callback_data="section_etisalat",
            style='danger', icon_custom_emoji_id=E_ETISALAT),
        types.InlineKeyboardButton("قسم تموين", callback_data="section_tamween",
            style='danger', icon_custom_emoji_id=E_TAMWEEN)
    )
    markup.add(
        types.InlineKeyboardButton("طلباتي", callback_data="section_orders",
            style='primary', icon_custom_emoji_id=E_ORDERS),
        types.InlineKeyboardButton("الإحالات", callback_data="section_referrals",
            style='primary', icon_custom_emoji_id=E_REFERRAL)
    )
    markup.add(types.InlineKeyboardButton("الدعم الفني", callback_data="section_support",
        style='success', icon_custom_emoji_id=E_SUPPORT))
    if is_admin(user_id) or is_section_admin_any(user_id):
        markup.add(types.InlineKeyboardButton("⚙️ قسم الادمن", callback_data="section_admin",
            style='danger', icon_custom_emoji_id=EMOJI_IDS[6]))
    return markup

def vodafone_markup():
    markup = types.InlineKeyboardMarkup()
    markup.add(types.InlineKeyboardButton("📱 سحب بيانات فودافون", callback_data="service_vodafone_data",
        style='danger', icon_custom_emoji_id=EMOJI_IDS[1]))
    markup.add(types.InlineKeyboardButton("💎 بيانات رقم مميز فودافون", callback_data="service_vodafone_vip",
        style='primary', icon_custom_emoji_id=EMOJI_IDS[2]))
    markup.add(types.InlineKeyboardButton("🔑 سحب ملكية سابقة 010", callback_data="service_vodafone_ownership",
        style='success', icon_custom_emoji_id=EMOJI_IDS[3]))
    markup.add(types.InlineKeyboardButton("🔙 رجوع", callback_data="back_main",
        style='danger', icon_custom_emoji_id=E_BACK))
    return markup

def we_markup():
    markup = types.InlineKeyboardMarkup()
    markup.add(types.InlineKeyboardButton("🔑 بطاقات 015", callback_data="we_cards_section",
        style='primary', icon_custom_emoji_id=EMOJI_IDS[5]))
    markup.add(types.InlineKeyboardButton("🔑 بيانات وي 015", callback_data="service_we_data",
        style='danger', icon_custom_emoji_id=EMOJI_IDS[7]))
    markup.add(types.InlineKeyboardButton("🔓 فتح كاشات 015", callback_data="service_we_open_cache_015",
        style='success', icon_custom_emoji_id=EMOJI_IDS[15]))
    markup.add(types.InlineKeyboardButton("🔙 رجوع", callback_data="back_main",
        style='success', icon_custom_emoji_id=E_BACK))
    return markup

def natera_markup():
    markup = types.InlineKeyboardMarkup()
    markup.add(types.InlineKeyboardButton("📱 أرقام نترا", callback_data="service_natera_numbers",
        style='danger', icon_custom_emoji_id=EMOJI_IDS[1]))
    markup.add(types.InlineKeyboardButton("🔙 رجوع", callback_data="back_main",
        style='success', icon_custom_emoji_id=E_BACK))
    return markup

def orange_markup():
    markup = types.InlineKeyboardMarkup()
    markup.add(types.InlineKeyboardButton("📱 بيانات أورنج", callback_data="service_orange_data",
        style='danger', icon_custom_emoji_id=EMOJI_IDS[1]))
    markup.add(types.InlineKeyboardButton("🔓 فتح كاشات", callback_data="service_orange_open_cache",
        style='primary', icon_custom_emoji_id=E_BACK))
    markup.add(types.InlineKeyboardButton("🔑 قفل كاشات", callback_data="service_orange_close_cache",
        style='danger', icon_custom_emoji_id=EMOJI_IDS[6]))
    markup.add(types.InlineKeyboardButton("🔙 رجوع", callback_data="back_main",
        style='success', icon_custom_emoji_id=E_BACK))
    return markup

def etisalat_markup():
    markup = types.InlineKeyboardMarkup()
    markup.add(types.InlineKeyboardButton("📱 بيانات اتصالات", callback_data="service_etisalat_data",
        style='primary', icon_custom_emoji_id=EMOJI_IDS[1]))
    markup.add(types.InlineKeyboardButton("🔙 رجوع", callback_data="back_main",
        style='success', icon_custom_emoji_id=E_BACK))
    return markup

def orders_markup():
    markup = types.InlineKeyboardMarkup()
    markup.add(
        types.InlineKeyboardButton("📋 الطلب", callback_data="noop",
            style='primary', icon_custom_emoji_id=EMOJI_IDS[8]),
        types.InlineKeyboardButton("📊 الحالة", callback_data="noop",
            style='success', icon_custom_emoji_id=EMOJI_IDS[9])
    )
    markup.add(types.InlineKeyboardButton("📭 لا توجد طلبات", callback_data="noop",
        style='danger', icon_custom_emoji_id=EMOJI_IDS[10]))
    markup.add(types.InlineKeyboardButton("🔙 رجوع", callback_data="back_main",
        style='success', icon_custom_emoji_id=E_BACK))
    return markup

def support_markup():
    markup = types.InlineKeyboardMarkup()
    markup.add(types.InlineKeyboardButton("📞 مشكلة في السحب", callback_data="support_withdrawal",
        style='danger', icon_custom_emoji_id=EMOJI_IDS[14]))
    markup.add(types.InlineKeyboardButton("❓ استفسار عام", callback_data="support_inquiry",
        style='primary', icon_custom_emoji_id=EMOJI_IDS[1]))
    markup.add(types.InlineKeyboardButton("🔍 بيانات مشكوك بها", callback_data="support_suspicious",
        style='success', icon_custom_emoji_id=EMOJI_IDS[19]))
    markup.add(types.InlineKeyboardButton("🔙 رجوع", callback_data="back_main",
        style='success', icon_custom_emoji_id=E_BACK))
    return markup

def referrals_markup():
    markup = types.InlineKeyboardMarkup()
    markup.add(types.InlineKeyboardButton("🔙 رجوع", callback_data="back_main",
        style='success', icon_custom_emoji_id=E_BACK))
    return markup

def section_admin_markup():
    markup = types.InlineKeyboardMarkup()
    markup.add(types.InlineKeyboardButton("━━━━ 📋 إدارة طلبات القسم ━━━━", callback_data="noop"))
    markup.add(types.InlineKeyboardButton("⏳ طلبات قسمي المعلقة", callback_data="sec_admin_pending",
        style='danger', icon_custom_emoji_id=EMOJI_IDS[19]))
    markup.add(types.InlineKeyboardButton("━━━━ ⚙️ إعدادات القسم ━━━━", callback_data="noop"))
    markup.add(
        types.InlineKeyboardButton("💰 تغيير رقم الكاش", callback_data="admin_change_cash",
            style='primary', icon_custom_emoji_id=EMOJI_IDS[16]),
        types.InlineKeyboardButton("💲 تغيير سعر الخدمة", callback_data="admin_change_price",
            style='success', icon_custom_emoji_id=EMOJI_IDS[17])
    )
    markup.add(types.InlineKeyboardButton("🔙 رجوع", callback_data="back_main",
        style='primary', icon_custom_emoji_id=E_BACK))
    return markup

def admin_markup():
    markup = types.InlineKeyboardMarkup()
    maintenance = is_maintenance_mode()
    maintenance_label = "🟢 تشغيل البوت" if maintenance else "🔴 وضع الصيانة"
    maintenance_style = 'success' if maintenance else 'danger'
    markup.add(types.InlineKeyboardButton(maintenance_label, callback_data="admin_maintenance_toggle",
        style=maintenance_style, icon_custom_emoji_id=EMOJI_IDS[14]))
    markup.add(
        types.InlineKeyboardButton("📢 إذاعة", callback_data="admin_broadcast",
            style='primary', icon_custom_emoji_id=E_BCAST),
        types.InlineKeyboardButton("📣 إعلان مثبت", callback_data="admin_announcement",
            style='danger', icon_custom_emoji_id=E_BCAST)
    )
    markup.add(types.InlineKeyboardButton("━━━━ 📂 إدارة الأقسام ━━━━", callback_data="noop"))
    markup.add(
        types.InlineKeyboardButton("➕ إضافة قسم", callback_data="admin_add_section",
            style='success', icon_custom_emoji_id=EMOJI_IDS[7]),
        types.InlineKeyboardButton("📂 إدارة الأقسام", callback_data="admin_manage_sections",
            style='primary', icon_custom_emoji_id=EMOJI_IDS[8])
    )
    markup.add(
        types.InlineKeyboardButton("⏸ تشغيل/إيقاف الأقسام", callback_data="admin_toggle_sections",
            style='danger', icon_custom_emoji_id=EMOJI_IDS[9]),
        types.InlineKeyboardButton("🎨 ألوان الأقسام", callback_data="admin_colors",
            style='primary', icon_custom_emoji_id=EMOJI_IDS[21])
    )
    markup.add(
        types.InlineKeyboardButton("📝 رسالة داخل الأقسام", callback_data="admin_edit_section_welcome",
            style='success', icon_custom_emoji_id=EMOJI_IDS[18]),
        types.InlineKeyboardButton("📝 رسالة داخل الأزرار", callback_data="admin_edit_button_welcome",
            style='primary', icon_custom_emoji_id=EMOJI_IDS[20])
    )
    markup.add(
        types.InlineKeyboardButton("🖼 صور الأقسام", callback_data="admin_section_images",
            style='success', icon_custom_emoji_id=EMOJI_IDS[3]),
        types.InlineKeyboardButton("💰 تغيير رقم الكاش", callback_data="admin_change_cash",
            style='danger', icon_custom_emoji_id=EMOJI_IDS[16])
    )
    markup.add(types.InlineKeyboardButton("━━━━ ⚙️ إعدادات البوت ━━━━", callback_data="noop"))
    markup.add(
        types.InlineKeyboardButton("✏️ رسالة الترحيب", callback_data="admin_edit_welcome",
            style='primary', icon_custom_emoji_id=EMOJI_IDS[2]),
        types.InlineKeyboardButton("🖼 صورة الترحيب", callback_data="admin_edit_image",
            style='success', icon_custom_emoji_id=EMOJI_IDS[3])
    )
    markup.add(
        types.InlineKeyboardButton("📌 الاشتراك الإجباري", callback_data="admin_subscription",
            style='danger', icon_custom_emoji_id=EMOJI_IDS[0]),
        types.InlineKeyboardButton("👤 حساب الدعم", callback_data="admin_support_account",
            style='primary', icon_custom_emoji_id=EMOJI_IDS[5])
    )
    markup.add(
        types.InlineKeyboardButton("🔗 قناة الثقة", callback_data="admin_trust_channel",
            style='danger', icon_custom_emoji_id=EMOJI_IDS[4]),
        types.InlineKeyboardButton("📡 إعداد قناة الثقة", callback_data="admin_setup_trust",
            style='success', icon_custom_emoji_id=EMOJI_IDS[4])
    )
    markup.add(types.InlineKeyboardButton("━━━━ 📋 إدارة الطلبات ━━━━", callback_data="noop"))
    markup.add(
        types.InlineKeyboardButton("⏳ الطلبات المعلقة", callback_data="admin_pending",
            style='danger', icon_custom_emoji_id=EMOJI_IDS[19]),
        types.InlineKeyboardButton("✅ الطلبات المقبولة", callback_data="admin_accepted_orders",
            style='success', icon_custom_emoji_id=EMOJI_IDS[0])
    )
    markup.add(
        types.InlineKeyboardButton("🔎 عرض طلب بالرقم", callback_data="admin_view_order",
            style='primary', icon_custom_emoji_id=EMOJI_IDS[1]),
        types.InlineKeyboardButton("🗓 طلبات بتاريخ", callback_data="admin_date_filter",
            style='success', icon_custom_emoji_id=EMOJI_IDS[18])
    )
    markup.add(
        types.InlineKeyboardButton("🔍 بحث متقدم", callback_data="admin_advanced_search",
            style='primary', icon_custom_emoji_id=EMOJI_IDS[1]),
        types.InlineKeyboardButton("📝 ملاحظات على طلب", callback_data="admin_order_notes",
            style='success', icon_custom_emoji_id=EMOJI_IDS[18])
    )
    markup.add(
        types.InlineKeyboardButton("📤 تصدير الطلبات", callback_data="admin_export_orders",
            style='danger', icon_custom_emoji_id=EMOJI_IDS[10]),
        types.InlineKeyboardButton("🗑 حذف طلب", callback_data="admin_delete_order",
            style='danger', icon_custom_emoji_id=EMOJI_IDS[14])
    )
    markup.add(
        types.InlineKeyboardButton("⚠️ تنبيه الطلبات", callback_data="admin_pending_alert_settings",
            style='primary', icon_custom_emoji_id=EMOJI_IDS[14]),
        types.InlineKeyboardButton("🚦 حد الطلبات اليومي", callback_data="admin_daily_limit",
            style='success', icon_custom_emoji_id=EMOJI_IDS[19])
    )
    markup.add(types.InlineKeyboardButton("━━━━ 👥 إدارة المستخدمين ━━━━", callback_data="noop"))
    markup.add(
        types.InlineKeyboardButton("👥 جميع المستخدمين", callback_data="admin_users",
            style='primary', icon_custom_emoji_id=EMOJI_IDS[13]),
        types.InlineKeyboardButton("🆕 أحدث المستخدمين", callback_data="admin_recent_users",
            style='success', icon_custom_emoji_id=EMOJI_IDS[13])
    )
    markup.add(
        types.InlineKeyboardButton("🏆 كبار المستخدمين", callback_data="admin_top_users",
            style='primary', icon_custom_emoji_id=EMOJI_IDS[13]),
        types.InlineKeyboardButton("📨 رسالة لمستخدم", callback_data="admin_msg_user",
            style='success', icon_custom_emoji_id=EMOJI_IDS[5])
    )
    markup.add(
        types.InlineKeyboardButton("🔍 بحث بـ ID", callback_data="admin_search_user",
            style='primary', icon_custom_emoji_id=EMOJI_IDS[1]),
        types.InlineKeyboardButton("🔎 بحث بالاسم", callback_data="admin_search_username",
            style='success', icon_custom_emoji_id=EMOJI_IDS[1])
    )
    markup.add(
        types.InlineKeyboardButton("🚫 حظر مستخدم", callback_data="admin_ban",
            style='danger', icon_custom_emoji_id=EMOJI_IDS[14]),
        types.InlineKeyboardButton("✅ فك حظر مستخدم", callback_data="admin_unban",
            style='success', icon_custom_emoji_id=EMOJI_IDS[0])
    )
    markup.add(
        types.InlineKeyboardButton("📋 قائمة المحظورين", callback_data="admin_banned_list",
            style='primary', icon_custom_emoji_id=EMOJI_IDS[1]),
        types.InlineKeyboardButton("⚡ ردود جاهزة", callback_data="admin_quick_replies",
            style='success', icon_custom_emoji_id=EMOJI_IDS[20])
    )
    markup.add(types.InlineKeyboardButton("━━━━ 📊 الإحصائيات ━━━━", callback_data="noop"))
    markup.add(
        types.InlineKeyboardButton("📊 إحصائيات عامة", callback_data="admin_stats",
            style='primary', icon_custom_emoji_id=E_STATS),
        types.InlineKeyboardButton("📈 إحصائيات تفصيلية", callback_data="admin_detailed_stats",
            style='success', icon_custom_emoji_id=EMOJI_IDS[22])
    )
    markup.add(types.InlineKeyboardButton("📊 إحصائيات الأقسام", callback_data="admin_section_stats",
        style='primary', icon_custom_emoji_id=EMOJI_IDS[8]))
    markup.add(types.InlineKeyboardButton("━━━━ 🛡 الصلاحيات والأدوات ━━━━", callback_data="noop"))
    markup.add(
        types.InlineKeyboardButton("💲 تغيير سعر الخدمة", callback_data="admin_change_price",
            style='danger', icon_custom_emoji_id=EMOJI_IDS[16]),
        types.InlineKeyboardButton("🛡 أدمن كامل", callback_data="admin_admins",
            style='primary', icon_custom_emoji_id=EMOJI_IDS[11])
    )
    markup.add(
        types.InlineKeyboardButton("🗂 أدمن قسم معين", callback_data="admin_section_admin",
            style='success', icon_custom_emoji_id=EMOJI_IDS[8]),
        types.InlineKeyboardButton("✨ إيموجي مميزة", callback_data="admin_emoji_guide",
            style='primary', icon_custom_emoji_id=EMOJI_IDS[21])
    )
    markup.add(types.InlineKeyboardButton("💾 نسخ احتياطي DB", callback_data="admin_db_backup",
        style='success', icon_custom_emoji_id=EMOJI_IDS[10]))
    markup.add(types.InlineKeyboardButton("🔙 رجوع", callback_data="back_main",
        style='success', icon_custom_emoji_id=E_BACK))
    return markup

def confirm_order_markup(service_key, remaining=59):
    secs = remaining % 60
    markup = types.InlineKeyboardMarkup()
    markup.add(types.InlineKeyboardButton(f"⏱ 00:{secs:02d}", callback_data="noop",
        style='primary', icon_custom_emoji_id=EMOJI_IDS[19]))
    markup.add(
        types.InlineKeyboardButton("✅ تأكيد", callback_data=f"confirm_order_{service_key}",
            style='success', icon_custom_emoji_id=E_CONFIRM),
        types.InlineKeyboardButton("❌ رفض", callback_data="cancel_order",
            style='danger', icon_custom_emoji_id=E_CANCEL)
    )
    return markup

def send_main_menu(chat_id, user_id):
    ann = get_announcement()
    if ann:
        try:
            bot.send_message(chat_id, f"📣 <b>إعلان هام</b>\n\n{ann}", parse_mode='HTML')
        except Exception:
            pass

    name = f'<a href="tg://user?id={user_id}">العميل</a>'
    welcome_text = get_setting('welcome_text', '').replace('{name}', name)
    welcome_image = get_setting('welcome_image', 'https://j.top4top.io/p_3793scp9c0.png')
    markup = main_menu_markup(user_id)
    try:
        bot.send_photo(chat_id, welcome_image, caption=welcome_text,
                       reply_markup=markup, parse_mode='HTML')
    except Exception:
        bot.send_message(chat_id, welcome_text, reply_markup=markup, parse_mode='HTML')

def send_subscription_screen(chat_id, user_id, not_subscribed):
    set_state(user_id, 'awaiting_subscription')
    text = (
        "👑 الاشتراك الإجباري\n\n"
        "عذراً، يجب الاشتراك في القنوات التالية أولاً:\n\n"
        "✨ بعد الاشتراك اضغط زر التحقق."
    )
    markup = subscription_markup(not_subscribed)
    bot.send_message(chat_id, text, reply_markup=markup)

def start_service_flow(chat_id, user_id, service_key):
    service = dict(SERVICES[service_key])
    dynamic_price = get_service_price(service_key)
    service['price'] = dynamic_price
    transfer_num = get_transfer_num(service['section'])
    custom_welcome = get_setting(f'service_welcome_{service_key}', '')
    set_state(user_id, 'await_quantity', service_key=service_key, service=service)

    if custom_welcome:
        text = custom_welcome
    else:
        text = (
            f"انت الآن داخل قسم: {service['emoji']} {service['name']}\n"
            f"سعر الخدمة لكل {service['quantity_label']}: {dynamic_price} جنيه\n"
            f"رقم التحويل: {transfer_num}\n\n"
            f"🎯 كم {service['quantity_label']} تريد تطبيق الخدمة عليه؟\n"
            f"✏️ أرسل العدد (أرقام فقط):"
        )
    bot.send_message(chat_id, text)

def send_captcha(chat_id, user_id):
    a = random.randint(1, 20)
    b = random.randint(5, 30)
    answer = a + b
    captcha_data[user_id] = {'answer': answer, 'attempts': 0}
    set_state(user_id, 'captcha')
    bot.send_message(
        chat_id,
        f"👑 مرحباً في البوت\n\n"
        f"✅ للتحقق من هويتك، يرجى حل المسألة التالية:\n\n"
        f"<b>{a} + {b} = ؟؟</b>",
        parse_mode='HTML'
    )

def is_section_disabled(section_key: str) -> bool:
    return get_setting(f'section_disabled_{section_key}', '0') == '1'

STOP_IMAGE_URL = 'https://j.top4top.io/p_3793scp9c0.png'

def send_section_with_image(chat_id, msg_id, section_key, text, markup):
    if is_section_disabled(section_key):
        back_m = types.InlineKeyboardMarkup()
        back_m.add(types.InlineKeyboardButton("🔙 رجوع", callback_data="back_main",
            style='success', icon_custom_emoji_id=E_BACK))
        try:
            bot.delete_message(chat_id, msg_id)
        except Exception:
            pass
        try:
            bot.send_photo(
                chat_id, STOP_IMAGE_URL,
                caption=(
                    f"🛡️ قسم {SECTION_ARABIC_NAMES.get(section_key, section_key)} متوقف مؤقتاً\n\n"
                    "سيعود قريباً."
                ),
                reply_markup=back_m, parse_mode='HTML'
            )
        except Exception:
            bot.send_message(
                chat_id,
                f"🛡️ قسم {SECTION_ARABIC_NAMES.get(section_key, section_key)} متوقف مؤقتاً\n\nسيعود قريباً.",
                reply_markup=back_m, parse_mode='HTML'
            )
        return

    img = get_section_image(section_key)
    try:
        bot.delete_message(chat_id, msg_id)
    except Exception:
        pass
    try:
        bot.send_photo(chat_id, img, caption=text, reply_markup=markup, parse_mode='HTML')
    except Exception:
        bot.send_message(chat_id, text, reply_markup=markup, parse_mode='HTML')

def _ban_user(chat_id, user_id):
    conn = get_db_connection()
    conn.execute('UPDATE users SET is_banned = 1 WHERE user_id = ?', (user_id,))
    conn.commit()
    conn.close()
    captcha_data.pop(user_id, None)
    clear_state(user_id)
    bot.send_message(chat_id, "❌ تم حظرك من البوت بسبب الإجابات الخاطئة المتكررة.")

@bot.message_handler(content_types=['text', 'photo', 'video', 'document', 'audio', 'voice'])
def handle_all_messages(message):
    user_id = message.from_user.id
    chat_id = message.chat.id
    text = message.text or message.caption or ''

    if is_maintenance_mode() and not is_admin(user_id) and not is_section_admin_any(user_id):
        bot.send_message(chat_id, get_maintenance_msg())
        return

    if message.content_type == 'text' and text.startswith('/start'):
        if check_user_banned(user_id):
            bot.send_message(chat_id, "❌ أنت محظور من استخدام البوت.")
            return

        username = message.from_user.username
        first_name = message.from_user.first_name or ''
        referred_by = None
        parts = text.split()
        if len(parts) > 1:
            try:
                ref_id = int(parts[1])
                if ref_id != user_id:
                    referred_by = ref_id
            except Exception:
                pass

        is_new = add_user(user_id, username, first_name, referred_by)

        if is_new:
            try:
                bot.send_message(
                    DEVELOPER_ID,
                    f"مستخدم جديد في البوت\n\n"
                    f"اليوزر: @{username or 'بدون'}\n"
                    f"الايدي: {user_id}"
                )
            except Exception:
                pass
            if referred_by:
                try:
                    bot.send_message(
                        referred_by,
                        f"تم دخول شخص عبر رابطك\n\n"
                        f"اليوزر: @{username or 'بدون'}\n"
                        f"الايدي: {user_id}"
                    )
                except Exception:
                    pass

        cancel_countdown(user_id)
        clear_state(user_id)
        if has_passed_captcha(user_id) or is_admin(user_id) or is_section_admin_any(user_id):
            is_ok, not_subscribed = check_subscription(user_id)
            if not is_ok:
                send_subscription_screen(chat_id, user_id, not_subscribed)
            else:
                send_main_menu(chat_id, user_id)
        else:
            send_captcha(chat_id, user_id)
        return

    if check_user_banned(user_id) and not is_admin(user_id):
        bot.send_message(chat_id, "❌ أنت محظور من استخدام البوت.")
        return

    state = get_state(user_id)

    if state == 'captcha':
        if user_id not in captcha_data:
            send_captcha(chat_id, user_id)
            return
        if message.content_type != 'text':
            bot.send_message(chat_id, "❌ أرسل رقماً صحيحاً فقط.")
            return
        try:
            answer = int(text.strip())
        except Exception:
            captcha_data[user_id]['attempts'] += 1
            remaining = 3 - captcha_data[user_id]['attempts']
            if remaining <= 0:
                _ban_user(chat_id, user_id)
                return
            bot.send_message(chat_id, f"❌ إجابة خاطئة! المحاولات المتبقية: {remaining}")
            return

        if answer == captcha_data[user_id]['answer']:
            captcha_data.pop(user_id, None)
            clear_state(user_id)
            mark_captcha_passed(user_id)
            is_ok, not_subscribed = check_subscription(user_id)
            if not is_ok:
                send_subscription_screen(chat_id, user_id, not_subscribed)
            else:
                send_main_menu(chat_id, user_id)
        else:
            captcha_data[user_id]['attempts'] += 1
            remaining = 3 - captcha_data[user_id]['attempts']
            if remaining <= 0:
                _ban_user(chat_id, user_id)
                return
            bot.send_message(chat_id, f"❌ إجابة خاطئة! المحاولات المتبقية: {remaining}")
        return

    if state == 'await_quantity':
        if message.content_type != 'text':
            bot.send_message(chat_id, "❌ يرجى إرسال رقم صحيح أكبر من صفر")
            return
        try:
            quantity = int(text.strip())
            if quantity <= 0:
                raise ValueError
        except Exception:
            bot.send_message(chat_id, "❌ يرجى إرسال رقم صحيح أكبر من صفر")
            return
        service = get_data(user_id, 'service')
        price = round(service['price'] * quantity, 2)
        set_state(user_id, 'await_receipt', quantity=quantity, price=price)
        bot.send_message(
            chat_id,
            f"✅ تم تحديد العدد: {quantity}\n"
            f"💰 السعر الإجمالي: {price} جنيه\n\n"
            f"📤 أرسل صورة إيصال التحويل:"
        )
        return

    if state == 'await_receipt':
        if message.content_type != 'photo':
            bot.send_message(chat_id, "❌ يرجى إرسال صورة الإيصال")
            return
        file_id = message.photo[-1].file_id
        set_state(user_id, 'await_wallet_num', receipt_file_id=file_id)
        bot.send_message(
            chat_id,
            "✅ تم استلام الإيصال!\n\n"
            "📱 أرسل رقم المحفظة التي تم التحويل منها:"
        )
        return

    if state == 'await_wallet_num':
        if message.content_type != 'text':
            bot.send_message(chat_id, "❌ يرجى إرسال رقم المحفظة")
            return
        set_state(user_id, 'await_wallet_name', wallet_num=text.strip())
        bot.send_message(chat_id, "✅ تم استلام رقم المحفظة!\n\n🏦 أرسل اسم المحفظة:")
        return

    if state == 'await_wallet_name':
        if message.content_type != 'text':
            bot.send_message(chat_id, "❌ يرجى إرسال اسم المحفظة")
            return
        service = get_data(user_id, 'service')
        set_state(user_id, 'await_target', wallet_name=text.strip())
        bot.send_message(chat_id, f"✅ تم استلام اسم المحفظة!\n\n{service['target_prompt']}")
        return

    if state == 'await_target':
        if message.content_type != 'text':
            bot.send_message(chat_id, "❌ يرجى إرسال الرقم المطلوب")
            return
        target_num = text.strip()
        service_key = get_data(user_id, 'service_key')
        service = get_data(user_id, 'service')
        quantity = get_data(user_id, 'quantity')
        price = get_data(user_id, 'price')
        wallet_num = get_data(user_id, 'wallet_num')
        wallet_name = get_data(user_id, 'wallet_name')
        receipt_file_id = get_data(user_id, 'receipt_file_id')

        daily_limit = get_daily_order_limit()
        if daily_limit > 0 and not is_admin(user_id):
            today_count = get_user_daily_orders(user_id)
            if today_count >= daily_limit:
                bot.send_message(chat_id,
                    f"🚦 <b>وصلت للحد اليومي من الطلبات</b>\n\n"
                    f"الحد المسموح: {daily_limit} طلب/يوم\n"
                    f"طلباتك اليوم: {today_count}\n\n"
                    f"يمكنك إرسال طلبات جديدة غداً ✅",
                    parse_mode='HTML')
                clear_state(user_id)
                return

        order_id, section_id = save_order(
            user_id, service_key, service['name'], service['service_code'],
            quantity, price, wallet_num, wallet_name, target_num, receipt_file_id,
            section=service.get('section', '')
        )

        summary_text = (
            f"📋 ملخص الطلب:\n\n"
            f"📱 الخدمة: {service['name']}\n"
            f"📱 رقم المحفظة: {wallet_num}\n"
            f"🏦 اسم المحفظة: {wallet_name}\n"
            f"📞 الرقم المستهدف: {target_num}\n"
            f"💰 المبلغ: {price} جنيه\n\n"
            f"⏳ لديك 59 ثانية لتأكيد البيانات\n"
            f"💎 اضغط تأكيد للإرسال أو إلغاء للخروج"
        )
        markup = confirm_order_markup(service_key, 59)
        has_photo = True
        try:
            sent = bot.send_photo(chat_id, receipt_file_id,
                                  caption=summary_text, reply_markup=markup)
        except Exception:
            has_photo = False
            sent = bot.send_message(chat_id, summary_text, reply_markup=markup)

        order_data = {
            'service_key': service_key,
            'service': service,
            'quantity': quantity,
            'price': price,
            'wallet_num': wallet_num,
            'wallet_name': wallet_name,
            'target_num': target_num,
            'receipt_file_id': receipt_file_id,
            'order_id': order_id,
            'section_id': section_id,
        }
        set_state(user_id, 'await_confirm',
                  confirm_msg_id=sent.message_id,
                  has_photo=has_photo,
                  target_num=target_num,
                  order_id=order_id,
                  section_id=section_id,
                  order_data=order_data)
        start_countdown(chat_id, user_id, sent.message_id, has_photo, order_data)
        return

    if state == 'support_message':
        ticket_type = get_data(user_id, 'ticket_type')
        support_photos = get_data(user_id, 'support_photos') or []

        if message.content_type == 'text' and text.strip() == 'تم':
            support_text = get_data(user_id, 'support_text') or ''
            conn = get_db_connection()
            c = conn.cursor()
            c.execute('INSERT INTO tickets (user_id, ticket_type, message) VALUES (?, ?, ?)',
                      (user_id, ticket_type, support_text))
            ticket_id = c.lastrowid
            for ph in support_photos:
                c.execute('INSERT INTO ticket_photos (ticket_id, file_id) VALUES (?, ?)', (ticket_id, ph))
            conn.commit()
            conn.close()

            bot.send_message(
                chat_id,
                f"✅ تم إرسال التذكرة بنجاح!\n\n"
                f"📋 رقم التذكرة: #{ticket_id}\n"
                f"📌 النوع: {ticket_type}\n\n"
                f"✨ سيتم الرد عليك قريباً"
            )

            dev_text = (
                f"🎫 <b>تذكرة جديدة #{ticket_id}</b>\n\n"
                f"👤 المستخدم: <a href='tg://user?id={user_id}'>{user_id}</a>\n"
                f"📌 النوع: {ticket_type}\n"
                f"💬 الرسالة:\n{support_text}"
            )
            t_markup = developer_ticket_markup(ticket_id)
            try:
                if support_photos:
                    bot.send_photo(DEVELOPER_ID, support_photos[0],
                                   caption=dev_text, reply_markup=t_markup, parse_mode='HTML')
                    for ph in support_photos[1:]:
                        bot.send_photo(DEVELOPER_ID, ph)
                else:
                    bot.send_message(DEVELOPER_ID, dev_text, reply_markup=t_markup, parse_mode='HTML')
            except Exception:
                pass

            clear_state(user_id)
            send_main_menu(chat_id, user_id)

        elif message.content_type == 'photo':
            file_id = message.photo[-1].file_id
            support_photos.append(file_id)
            set_state(user_id, 'support_message', support_photos=support_photos)
            bot.send_message(chat_id, "📝 تم حفظ الصورة. أرسل صوراً أخرى أو اكتب \"تم\" للإنهاء")

        elif message.content_type == 'text':
            current = get_data(user_id, 'support_text') or ''
            new_text = (current + '\n' + text).strip()
            set_state(user_id, 'support_message', support_text=new_text)
            bot.send_message(chat_id, "📝 تم حفظ الرسالة. أرسل صوراً أو اكتب \"تم\" للإنهاء")
        return

    if not is_admin(user_id) and not is_section_admin_any(user_id):
        return

    user_sections = get_user_sections(user_id)

    if state == 'admin_broadcast':
        if not is_admin(user_id):
            return
        conn = get_db_connection()
        users = conn.execute('SELECT user_id FROM users').fetchall()
        conn.close()
        success = 0
        for u in users:
            try:
                if message.content_type == 'text':
                    bot.send_message(u['user_id'],
                                     f"📢 إذاعة من الإدارة\n\n{text}")
                elif message.content_type == 'photo':
                    bot.send_photo(u['user_id'], message.photo[-1].file_id,
                                   caption=f"📢 إذاعة من الإدارة\n\n{message.caption or ''}")
                elif message.content_type == 'video':
                    bot.send_video(u['user_id'], message.video.file_id,
                                   caption=f"📢 إذاعة من الإدارة\n\n{message.caption or ''}")
                success += 1
                time.sleep(0.04)
            except Exception:
                pass
        bot.send_message(chat_id, f"✅ تم إرسال الإذاعة لـ {success} مستخدم")
        clear_state(user_id)
        return

    if state == 'admin_edit_welcome':
        if not is_admin(user_id):
            return
        if message.content_type == 'text':
            set_setting('welcome_text', text)
            bot.send_message(chat_id, "✅ تم تحديث رسالة الترحيب")
        clear_state(user_id)
        return

    if state == 'admin_edit_image':
        if not is_admin(user_id):
            return
        if message.content_type == 'text':
            set_setting('welcome_image', text.strip())
            bot.send_message(chat_id, "✅ تم تحديث صورة الترحيب")
        clear_state(user_id)
        return

    if state == 'admin_trust_channel':
        if not is_admin(user_id):
            return
        if message.content_type == 'text':
            channel_id = text.strip()
            set_setting('trust_channel_id', channel_id)
            current = get_setting('trust_channel_id', '')
            bot.send_message(chat_id,
                f"✅ تم حفظ قناة الثقة\n"
                f"📡 الـ ID: <code>{current}</code>",
                parse_mode='HTML')
        clear_state(user_id)
        return

    if state == 'admin_set_section_image':
        if not is_admin(user_id):
            return
        if message.content_type == 'text':
            section_key = get_data(user_id, 'section_image_key')
            image_url = text.strip()
            set_setting(f'image_{section_key}', image_url)
            section_names = {
                'vodafone': 'فودافون', 'we': 'وي', 'natera': 'النترا',
                'orange': 'أورنج', 'etisalat': 'اتصالات', 'tamween': 'تموين',
                'main': 'الرئيسية'
            }
            sname = section_names.get(section_key, section_key)
            bot.send_message(chat_id, f"✅ تم تحديث صورة قسم {sname}")
        clear_state(user_id)
        return

    if state == 'admin_support_account':
        if not is_admin(user_id):
            return
        if message.content_type == 'text':
            set_setting('support_username', text.strip())
            bot.send_message(chat_id, "✅ تم حفظ حساب الدعم")
        clear_state(user_id)
        return

    if state == 'admin_add_sub_telegram':
        if not is_admin(user_id):
            return
        if message.content_type == 'text':
            channel = text.strip()
            if not channel.startswith('@'):
                channel = '@' + channel
            try:
                chat_info = bot.get_chat(channel)
                name = chat_info.title or channel
            except Exception:
                name = channel
            conn = get_db_connection()
            conn.execute('INSERT INTO subscriptions (channel_id, channel_name, sub_type) VALUES (?, ?, ?)',
                         (channel, name, 'telegram'))
            conn.commit()
            conn.close()
            bot.send_message(chat_id, f"✅ تم إضافة قناة {name} للاشتراك الإجباري")
        clear_state(user_id)
        return

    if state == 'admin_add_sub_link':
        if not is_admin(user_id):
            return
        if message.content_type == 'text':
            url = text.strip()
            conn = get_db_connection()
            conn.execute('INSERT INTO subscriptions (channel_id, channel_name, sub_type) VALUES (?, ?, ?)',
                         (url, 'رابط', 'url'))
            conn.commit()
            conn.close()
            bot.send_message(chat_id, "✅ تم إضافة الرابط للاشتراك الإجباري")
        clear_state(user_id)
        return

    if state == 'admin_add_admin':
        if not is_admin(user_id):
            return
        if message.content_type == 'text':
            identifier = text.strip().lstrip('@')
            try:
                if identifier.isdigit():
                    new_uid = int(identifier)
                    uname = identifier
                else:
                    info = bot.get_chat(f'@{identifier}')
                    new_uid = info.id
                    uname = identifier
                conn = get_db_connection()
                conn.execute('INSERT OR REPLACE INTO admins (user_id, username) VALUES (?, ?)', (new_uid, uname))
                conn.commit()
                conn.close()
                bot.send_message(chat_id, f"✅ تم إضافة المشرف {uname}")
            except Exception as e:
                bot.send_message(chat_id, f"❌ خطأ: {e}")
        clear_state(user_id)
        return

    if state == 'admin_add_section_name':
        if not is_admin(user_id):
            return
        if message.content_type == 'text':
            section_name = text.strip()
            set_state(user_id, 'admin_add_section_pos', new_section_name=section_name)
            markup = types.InlineKeyboardMarkup()
            markup.add(
                types.InlineKeyboardButton("⬆️ فوق الأزرار", callback_data="admin_sec_pos_above",
                    style='primary', icon_custom_emoji_id=EMOJI_IDS[22]),
                types.InlineKeyboardButton("⬇️ تحت الأزرار", callback_data="admin_sec_pos_below",
                    style='success', icon_custom_emoji_id=EMOJI_IDS[12])
            )
            bot.send_message(chat_id, f"📍 أين تريد إضافة قسم '{section_name}'؟", reply_markup=markup)
        return

    if state == 'admin_add_section_welcome':
        if not is_admin(user_id):
            return
        if message.content_type == 'text':
            section_name = get_data(user_id, 'new_section_name')
            position = get_data(user_id, 'section_position', 'after')
            welcome_text_val = text.strip() if text.strip() != '-' else ''
            conn = get_db_connection()
            conn.execute('INSERT INTO dynamic_sections (section_name, welcome_text, position) VALUES (?, ?, ?)',
                         (section_name, welcome_text_val, position))
            conn.commit()
            conn.close()
            bot.send_message(chat_id, f"✅ تم إضافة قسم '{section_name}'")
            clear_state(user_id)
        return

    if state == 'admin_edit_sec_welcome':
        if not is_admin(user_id):
            return
        if message.content_type == 'text':
            section = get_data(user_id, 'editing_section')
            set_setting(f'section_welcome_{section}', text)
            bot.send_message(chat_id, f"✅ تم تحديث رسالة ترحيب قسم {section}")
        clear_state(user_id)
        return

    if state == 'admin_edit_btn_welcome':
        if not is_admin(user_id):
            return
        if message.content_type == 'text':
            skey = get_data(user_id, 'editing_service')
            set_setting(f'service_welcome_{skey}', text)
            bot.send_message(chat_id, f"✅ تم تحديث رسالة الخدمة")
        clear_state(user_id)
        return

    if state == 'admin_change_cash':
        section = get_data(user_id, 'cash_section')
        if user_sections and section not in user_sections:
            bot.send_message(chat_id, "لا يمكنك تغيير كاش هذا القسم 🛡️")
            clear_state(user_id)
            return
        if message.content_type == 'text':
            new_num = text.strip()
            set_setting(f'cash_{section}', new_num)
            bot.send_message(chat_id, f"✅ تم تحديث رقم الكاش لقسم {section} إلى {new_num}")
        clear_state(user_id)
        return

    if state == 'admin_ban_id':
        if not is_admin(user_id):
            return
        if message.content_type == 'text':
            try:
                target = int(text.strip())
                conn = get_db_connection()
                conn.execute('UPDATE users SET is_banned = 1 WHERE user_id = ?', (target,))
                conn.commit()
                conn.close()
                bot.send_message(chat_id, f"✅ تم حظر المستخدم {target}")
                try:
                    bot.send_message(target, "🚫 تم حظرك من البوت.")
                except Exception:
                    pass
            except Exception:
                bot.send_message(chat_id, "❌ يرجى إرسال ID رقمي صحيح.")
        clear_state(user_id)
        return

    if state == 'admin_unban_id':
        if not is_admin(user_id):
            return
        if message.content_type == 'text':
            try:
                target = int(text.strip())
                conn = get_db_connection()
                conn.execute('UPDATE users SET is_banned = 0 WHERE user_id = ?', (target,))
                conn.commit()
                conn.close()
                bot.send_message(chat_id, f"✅ تم فك حظر المستخدم {target}")
                try:
                    bot.send_message(target, "✅ تم رفع الحظر، يمكنك استخدام البوت مجدداً.")
                except Exception:
                    pass
            except Exception:
                bot.send_message(chat_id, "❌ يرجى إرسال ID رقمي صحيح.")
        clear_state(user_id)
        return

    if state == 'admin_msg_user_id':
        if not is_admin(user_id):
            return
        if message.content_type == 'text':
            try:
                target = int(text.strip())
                set_state(user_id, 'admin_msg_user_text', msg_target_id=target)
                bot.send_message(chat_id, f"✏️ أرسل الرسالة للمستخدم {target}:")
            except Exception:
                bot.send_message(chat_id, "❌ يرجى إرسال ID رقمي صحيح.")
                clear_state(user_id)
        return

    if state == 'admin_msg_user_text':
        if not is_admin(user_id):
            return
        target = get_data(user_id, 'msg_target_id')
        if target:
            try:
                if message.content_type == 'text':
                    bot.send_message(target, f"📨 رسالة من الإدارة:\n\n{text}")
                elif message.content_type == 'photo':
                    bot.send_photo(target, message.photo[-1].file_id,
                                   caption=f"📨 رسالة من الإدارة:\n\n{message.caption or ''}")
                elif message.content_type == 'video':
                    bot.send_video(target, message.video.file_id,
                                   caption=f"📨 رسالة من الإدارة:\n\n{message.caption or ''}")
                bot.send_message(chat_id, f"✅ تم إرسال الرسالة للمستخدم {target}")
            except Exception as e:
                bot.send_message(chat_id, f"❌ فشل الإرسال: {e}")
        clear_state(user_id)
        return

    if state == 'admin_search_user_id':
        if not is_admin(user_id):
            return
        if message.content_type == 'text':
            try:
                target = int(text.strip())
                row, orders_cnt = get_user_info(target)
                if row:
                    ref_cnt = get_referral_count(target)
                    info = (
                        f"🔍 <b>بيانات المستخدم</b>\n\n"
                        f"👤 الاسم: {row['first_name']}\n"
                        f"🆔 الـ ID: <code>{row['user_id']}</code>\n"
                        f"🔗 اليوزر: @{row['username'] or 'بدون'}\n"
                        f"📅 تاريخ الانضمام: {row['joined_at']}\n"
                        f"📦 عدد الطلبات: {orders_cnt}\n"
                        f"👥 الإحالات: {ref_cnt}\n"
                        f"🚫 محظور: {'نعم' if row['is_banned'] else 'لا'}\n"
                        f"✅ تجاوز الكابتشا: {'نعم' if row['captcha_passed'] else 'لا'}"
                    )
                    markup = types.InlineKeyboardMarkup()
                    if row['is_banned']:
                        markup.add(types.InlineKeyboardButton(
                            "✅ فك الحظر", callback_data=f"admin_quick_unban_{target}",
                            style='success', icon_custom_emoji_id=EMOJI_IDS[0]))
                    else:
                        markup.add(types.InlineKeyboardButton(
                            "🚫 حظر", callback_data=f"admin_quick_ban_{target}",
                            style='danger', icon_custom_emoji_id=EMOJI_IDS[14]))
                    markup.add(types.InlineKeyboardButton(
                        "📨 إرسال رسالة", callback_data=f"admin_quick_msg_{target}",
                        style='primary', icon_custom_emoji_id=EMOJI_IDS[5]))
                    bot.send_message(chat_id, info, reply_markup=markup, parse_mode='HTML')
                else:
                    bot.send_message(chat_id, "❌ المستخدم غير مسجل.")
            except Exception:
                bot.send_message(chat_id, "❌ يرجى إرسال ID رقمي صحيح.")
        clear_state(user_id)
        return

    if state == 'admin_change_price_val':
        skey = get_data(user_id, 'price_service_key')
        if user_sections and SERVICES.get(skey, {}).get('section') not in user_sections:
            bot.send_message(chat_id, "لا يمكنك تغيير سعر هذه الخدمة 🛡️")
            clear_state(user_id)
            return
        if message.content_type == 'text':
            try:
                new_price = float(text.strip())
                conn = get_db_connection()
                conn.execute('INSERT OR REPLACE INTO service_prices (service_key, price) VALUES (?, ?)',
                             (skey, new_price))
                conn.commit()
                conn.close()
                svc_name = SERVICES.get(skey, {}).get('name', skey)
                bot.send_message(chat_id, f"✅ تم تغيير سعر خدمة {svc_name} إلى {new_price} جنيه")
            except Exception:
                bot.send_message(chat_id, "❌ يرجى إرسال رقم صحيح.")
        clear_state(user_id)
        return

    if state == 'admin_add_section_admin_id':
        if not is_admin(user_id):
            return
        if message.content_type == 'text':
            section = get_data(user_id, 'sec_admin_section')
            try:
                target = int(text.strip())
                conn = get_db_connection()
                conn.execute('INSERT OR IGNORE INTO section_admins (user_id, username, section) VALUES (?, ?, ?)',
                             (target, str(target), section))
                conn.commit()
                conn.close()
                section_names = {
                    'vodafone': 'فودافون', 'we': 'وي', 'natera': 'النترا',
                    'orange': 'أورنج', 'etisalat': 'اتصالات', 'tamween': 'تموين'
                }
                bot.send_message(chat_id,
                    f"✅ تم إضافة المستخدم {target} كادمن لقسم {section_names.get(section, section)}")
                try:
                    bot.send_message(target,
                        f"🎉 تم تعيينك كادمن لقسم {section_names.get(section, section)}.\nيمكنك الآن استخدام لوحة التحكم.")
                except Exception:
                    pass
            except Exception:
                bot.send_message(chat_id, "❌ يرجى إرسال ID رقمي صحيح.")
        clear_state(user_id)
        return

    if state == 'admin_view_order_id':
        if not is_admin(user_id):
            return
        if message.content_type == 'text':
            try:
                oid = int(text.strip())
                conn = get_db_connection()
                row = conn.execute('SELECT * FROM orders WHERE id = ?', (oid,)).fetchone()
                conn.close()
                if row:
                    status_map = {'pending': '⏳ معلق', 'accepted': '✅ مقبول', 'rejected': '❌ مرفوض'}
                    notes = get_order_notes(oid)
                    notes_section = f"\n\n📌 <b>الملاحظات:</b>\n{notes}" if notes else ""
                    info = (
                        f"📦 <b>تفاصيل الطلب #{oid}</b>\n\n"
                        f"👤 المستخدم: <code>{row['user_id']}</code>\n"
                        f"🏷 الخدمة: {row['service_name']}\n"
                        f"📝 الكود: {row['service_code']}\n"
                        f"🔢 الكمية: {row['quantity']}\n"
                        f"💰 السعر: {row['price']} جنيه\n"
                        f"📱 محفظة من: {row['wallet_num']}\n"
                        f"👤 اسم المحفظة: {row['wallet_name']}\n"
                        f"🎯 الرقم المستهدف: {row['target_num']}\n"
                        f"📌 الحالة: {status_map.get(row['status'], row['status'])}\n"
                        f"📅 التاريخ: {row['created_at']}"
                        f"{notes_section}"
                    )
                    markup = types.InlineKeyboardMarkup()
                    if row['status'] == 'pending':
                        markup.add(
                            types.InlineKeyboardButton("✅ قبول", callback_data=f"dev_accept_{oid}",
                                style='success', icon_custom_emoji_id=E_CONFIRM),
                            types.InlineKeyboardButton("❌ رفض", callback_data=f"dev_reject_{oid}",
                                style='danger', icon_custom_emoji_id=E_CANCEL)
                        )
                    markup.add(types.InlineKeyboardButton(
                        "📤 عرض الإيصال", callback_data=f"admin_show_receipt_{oid}",
                        style='primary', icon_custom_emoji_id=EMOJI_IDS[11]))
                    markup.add(types.InlineKeyboardButton(
                        "📝 إضافة/عرض ملاحظة", callback_data=f"admin_note_order_{oid}",
                        style='success', icon_custom_emoji_id=EMOJI_IDS[18]))
                    bot.send_message(chat_id, info, reply_markup=markup, parse_mode='HTML')
                else:
                    bot.send_message(chat_id, "❌ لا يوجد طلب بهذا الرقم.")
            except Exception:
                bot.send_message(chat_id, "❌ يرجى إرسال رقم طلب صحيح.")
        clear_state(user_id)
        return

    if state == 'sec_delivering_order':
        order_id = get_data(user_id, 'deliver_order_id')
        conn = get_db_connection()
        order_row = conn.execute('SELECT * FROM orders WHERE id = ?', (order_id,)).fetchone()
        client_row = conn.execute('SELECT first_name, username FROM users WHERE user_id = ?',
                                  (order_row['user_id'] if order_row else 0,)).fetchone() if order_row else None
        conn.close()
        if not order_row:
            bot.send_message(chat_id, "❌ لم يُعثر على الطلب.")
            clear_state(user_id)
            return
        target_uid = order_row['user_id']
        client_name = (client_row['first_name'] or client_row['username'] or str(target_uid)) if client_row else str(target_uid)
        notice = f"📦 <b>تم تسليم طلبك #{order_id}</b>\n\n"
        try:
            ct = message.content_type
            if ct == 'text':
                bot.send_message(target_uid, notice + text, parse_mode='HTML')
            elif ct == 'photo':
                cap = notice + (message.caption or '')
                bot.send_photo(target_uid, message.photo[-1].file_id, caption=cap, parse_mode='HTML')
            elif ct == 'video':
                cap = notice + (message.caption or '')
                bot.send_video(target_uid, message.video.file_id, caption=cap, parse_mode='HTML')
            elif ct == 'audio':
                cap = notice + (message.caption or '')
                bot.send_audio(target_uid, message.audio.file_id, caption=cap, parse_mode='HTML')
            elif ct == 'voice':
                bot.send_message(target_uid, notice, parse_mode='HTML')
                bot.send_voice(target_uid, message.voice.file_id)
            elif ct == 'document':
                cap = notice + (message.caption or '')
                bot.send_document(target_uid, message.document.file_id, caption=cap, parse_mode='HTML')
            elif ct == 'sticker':
                bot.send_message(target_uid, notice, parse_mode='HTML')
                bot.send_sticker(target_uid, message.sticker.file_id)
            elif ct == 'video_note':
                bot.send_message(target_uid, notice, parse_mode='HTML')
                bot.send_video_note(target_uid, message.video_note.file_id)
            elif ct == 'animation':
                cap = notice + (message.caption or '')
                bot.send_animation(target_uid, message.animation.file_id, caption=cap, parse_mode='HTML')
            else:
                bot.forward_message(target_uid, chat_id, message.message_id)
                bot.send_message(target_uid, notice, parse_mode='HTML')
            conn2 = get_db_connection()
            conn2.execute("UPDATE orders SET status='accepted' WHERE id=?", (order_id,))
            conn2.commit()
            conn2.close()
            bot.send_message(chat_id, f"✅ تم تسليم الطلب #{order_id} للعميل")
            RATING_OPTIONS = [
                ("⭐⭐⭐⭐⭐ ممتاز", "5"),
                ("⭐⭐⭐⭐ جيد جداً", "4"),
                ("⭐⭐⭐ جيد", "3"),
                ("⭐⭐ مقبول", "2"),
                ("⭐ ضعيف", "1"),
            ]
            rate_markup = types.InlineKeyboardMarkup()
            for label, val in RATING_OPTIONS:
                rate_markup.add(types.InlineKeyboardButton(
                    label, callback_data=f"sec_rate_{order_id}_{val}",
                    style='primary', icon_custom_emoji_id=EMOJI_IDS[23]))
            try:
                bot.send_message(
                    target_uid,
                    f"⭐ <b>قيم الخدمة</b>\n\n"
                    f"كيف تقيم تجربتك مع الطلب #{order_id}؟",
                    reply_markup=rate_markup, parse_mode='HTML'
                )
            except Exception:
                pass
            threading.Thread(target=post_delivery_to_trust_channel,
                             args=(order_row, client_name, ''), daemon=True).start()
        except Exception as e:
            bot.send_message(chat_id, f"❌ خطأ في الإرسال: {e}")
        clear_state(user_id)
        return

    if state == 'admin_reply_order':
        if not is_admin(user_id):
            return
        order_id = get_data(user_id, 'reply_order_id')
        conn = get_db_connection()
        row = conn.execute('SELECT user_id FROM orders WHERE id = ?', (order_id,)).fetchone()
        conn.close()
        if row:
            target_uid = row['user_id']
            try:
                if message.content_type == 'text':
                    bot.send_message(target_uid, f"💬 رد من الإدارة على طلبك #{order_id}:\n\n{text}")
                elif message.content_type == 'photo':
                    bot.send_photo(target_uid, message.photo[-1].file_id,
                                   caption=f"💬 رد من الإدارة على طلبك #{order_id}:\n\n{message.caption or ''}")
                elif message.content_type == 'video':
                    bot.send_video(target_uid, message.video.file_id,
                                   caption=f"💬 رد من الإدارة على طلبك #{order_id}:\n\n{message.caption or ''}")
                bot.send_message(chat_id, "✅ تم إرسال الرد للمستخدم.")
            except Exception as e:
                bot.send_message(chat_id, f"❌ خطأ: {e}")
        clear_state(user_id)
        return

    if state == 'admin_reply_ticket':
        if not is_admin(user_id):
            return
        ticket_id = get_data(user_id, 'reply_ticket_id')
        conn = get_db_connection()
        row = conn.execute('SELECT user_id FROM tickets WHERE id = ?', (ticket_id,)).fetchone()
        conn.close()
        if row:
            target_uid = row['user_id']
            try:
                if message.content_type == 'text':
                    bot.send_message(target_uid, f"💬 رد من الإدارة على تذكرتك #{ticket_id}:\n\n{text}")
                elif message.content_type == 'photo':
                    bot.send_photo(target_uid, message.photo[-1].file_id,
                                   caption=f"💬 رد من الإدارة على تذكرتك #{ticket_id}:\n\n{message.caption or ''}")
                elif message.content_type == 'video':
                    bot.send_video(target_uid, message.video.file_id,
                                   caption=f"💬 رد من الإدارة على تذكرتك #{ticket_id}:\n\n{message.caption or ''}")
                bot.send_message(chat_id, "✅ تم إرسال الرد.")
            except Exception as e:
                bot.send_message(chat_id, f"❌ خطأ: {e}")
        clear_state(user_id)
        return

    if state == 'admin_advanced_search_input':
        if not is_admin(user_id):
            return
        if message.content_type != 'text':
            bot.send_message(chat_id, "❌ أرسل نصاً للبحث.")
            return
        query = text.strip()
        results = search_orders_advanced(query)
        if not results:
            bot.send_message(chat_id, f"❌ لا توجد نتائج للبحث عن: {query}")
        else:
            bot.send_message(chat_id, f"🔍 نتائج البحث عن «{query}» ({len(results)} نتيجة):")
            for row in results:
                status_map = {'pending': '⏳ معلق', 'accepted': '✅ مقبول', 'rejected': '❌ مرفوض'}
                info = (
                    f"📋 طلب #{row['id']}\n"
                    f"📱 الخدمة: {row['service_name']}\n"
                    f"📞 الرقم المستهدف: {row['target_num']}\n"
                    f"💳 محفظة: {row['wallet_num']}\n"
                    f"💰 السعر: {row['price']} جنيه\n"
                    f"📌 الحالة: {status_map.get(row['status'], row['status'])}\n"
                    f"📅 التاريخ: {row['created_at'][:16]}"
                )
                markup = types.InlineKeyboardMarkup()
                if row['status'] == 'pending':
                    markup.add(
                        types.InlineKeyboardButton("✅ قبول", callback_data=f"dev_accept_{row['id']}",
                            style='success', icon_custom_emoji_id=E_CONFIRM),
                        types.InlineKeyboardButton("❌ رفض", callback_data=f"dev_reject_{row['id']}",
                            style='danger', icon_custom_emoji_id=E_CANCEL)
                    )
                markup.add(types.InlineKeyboardButton("📝 إضافة ملاحظة", callback_data=f"admin_note_order_{row['id']}",
                    style='primary', icon_custom_emoji_id=EMOJI_IDS[18]))
                try:
                    bot.send_photo(chat_id, row['receipt_file_id'], caption=info, reply_markup=markup, parse_mode='HTML')
                except Exception:
                    bot.send_message(chat_id, info, reply_markup=markup)
        clear_state(user_id)
        return

    if state == 'admin_date_filter_input':
        if not is_admin(user_id):
            return
        if message.content_type != 'text':
            bot.send_message(chat_id, "❌ أرسل تاريخاً بالصيغة YYYY-MM-DD")
            return
        date_str = text.strip()
        try:
            datetime.strptime(date_str, '%Y-%m-%d')
        except ValueError:
            bot.send_message(chat_id, "❌ صيغة التاريخ خاطئة. المطلوب: YYYY-MM-DD\nمثال: 2025-01-15")
            clear_state(user_id)
            return
        rows = get_orders_by_date(date_str)
        daily_income = get_daily_income(date_str)
        if not rows:
            bot.send_message(chat_id, f"📭 لا توجد طلبات بتاريخ {date_str}")
        else:
            status_map = {'pending': '⏳', 'accepted': '✅', 'rejected': '❌'}
            lines = [f"🗓 طلبات يوم {date_str} ({len(rows)} طلب)\n💰 الدخل: {daily_income} جنيه\n"]
            for o in rows:
                st = status_map.get(o['status'], '❓')
                lines.append(f"{st} #{o['id']} | {o['service_name']} | {o['target_num']} | {o['price']} جنيه")
            bot.send_message(chat_id, '\n'.join(lines))
        clear_state(user_id)
        return

    if state == 'admin_note_order_input':
        if not is_admin(user_id):
            return
        if message.content_type != 'text':
            bot.send_message(chat_id, "❌ أرسل نصاً للملاحظة.")
            return
        order_id = get_data(user_id, 'note_order_id')
        add_order_note(order_id, text.strip(), user_id)
        bot.send_message(chat_id, f"✅ تم إضافة الملاحظة على الطلب #{order_id}")
        clear_state(user_id)
        return

    if state == 'admin_pending_alert_threshold_input':
        if not is_admin(user_id):
            return
        if message.content_type != 'text':
            clear_state(user_id)
            return
        try:
            threshold = int(text.strip())
            set_setting('pending_alert_threshold', str(threshold))
            bot.send_message(chat_id, f"✅ تم ضبط تنبيه الطلبات المعلقة على {threshold} طلب")
        except ValueError:
            bot.send_message(chat_id, "❌ أرسل رقماً صحيحاً.")
        clear_state(user_id)
        return

    if state == 'admin_maintenance_msg_input':
        if not is_admin(user_id):
            return
        if message.content_type == 'text':
            set_setting('maintenance_msg', text.strip())
            set_setting('maintenance_mode', '1')
            bot.send_message(chat_id, "✅ تم تفعيل وضع الصيانة مع الرسالة المخصصة.\n\nلإيقاف الصيانة اضغط «🟢 تشغيل البوت».")
        clear_state(user_id)
        return

    if state == 'admin_note_order_id_input':
        if not is_admin(user_id):
            return
        if message.content_type != 'text':
            clear_state(user_id)
            return
        try:
            order_id = int(text.strip())
            conn = get_db_connection()
            row = conn.execute('SELECT id FROM orders WHERE id=?', (order_id,)).fetchone()
            conn.close()
            if not row:
                bot.send_message(chat_id, "❌ لا يوجد طلب بهذا الرقم.")
                clear_state(user_id)
                return
            existing = get_order_notes(order_id)
            existing_txt = f"\n\n📌 الملاحظات الحالية:\n{existing}" if existing else "\n\n📭 لا توجد ملاحظات سابقة."
            set_state(user_id, 'admin_note_order_input', note_order_id=order_id)
            bot.send_message(chat_id, f"📝 اكتب ملاحظتك على الطلب #{order_id}:{existing_txt}")
        except ValueError:
            bot.send_message(chat_id, "❌ أرسل رقم طلب صحيح.")
            clear_state(user_id)
        return

    if state == 'admin_qr_target_input':
        if not is_admin(user_id):
            return
        if message.content_type != 'text':
            clear_state(user_id)
            return
        try:
            target_uid = int(text.strip())
            qr_idx = get_data(user_id, 'qr_index')
            reply_text = QUICK_REPLIES[qr_idx]
            bot.send_message(target_uid, f"📨 رسالة من الإدارة:\n\n{reply_text}")
            bot.send_message(chat_id, f"✅ تم إرسال الرد الجاهز للمستخدم {target_uid}")
        except Exception as e:
            bot.send_message(chat_id, f"❌ خطأ: {e}")
        clear_state(user_id)
        return

    if state == 'admin_announcement_input':
        if not is_admin(user_id):
            return
        if message.content_type != 'text':
            clear_state(user_id)
            return
        set_announcement(text.strip())
        bot.send_message(chat_id,
            "✅ تم حفظ الإعلان المثبت.\n\nسيظهر لكل مستخدم عند بدء البوت.\n\n"
            f"📣 نص الإعلان:\n{text.strip()}")
        clear_state(user_id)
        return

    if state == 'admin_daily_limit_input':
        if not is_admin(user_id):
            return
        if message.content_type != 'text':
            clear_state(user_id)
            return
        try:
            limit_val = int(text.strip())
            set_setting('daily_order_limit', str(limit_val))
            if limit_val == 0:
                bot.send_message(chat_id, "✅ تم إلغاء حد الطلبات اليومي (غير محدود).")
            else:
                bot.send_message(chat_id, f"✅ تم ضبط حد الطلبات اليومي على {limit_val} طلب لكل مستخدم.")
        except ValueError:
            bot.send_message(chat_id, "❌ أرسل رقماً صحيحاً (0 = بلا حد).")
        clear_state(user_id)
        return

    if state == 'admin_search_username_input':
        if not is_admin(user_id):
            return
        if message.content_type != 'text':
            clear_state(user_id)
            return
        query = text.strip().lstrip('@')
        conn = get_db_connection()
        rows = conn.execute(
            "SELECT * FROM users WHERE username LIKE ? OR first_name LIKE ? ORDER BY id DESC LIMIT 10",
            (f'%{query}%', f'%{query}%')
        ).fetchall()
        conn.close()
        if not rows:
            bot.send_message(chat_id, f"❌ لا يوجد مستخدم بالاسم «{query}»")
        else:
            for u in rows:
                uname = f"@{u['username']}" if u['username'] else 'بدون'
                banned = '🚫 محظور' if check_user_banned(u['user_id']) else '✅ نشط'
                total_orders = get_db_connection()
                ord_count = total_orders.execute(
                    "SELECT COUNT(*) as c FROM orders WHERE user_id=?", (u['user_id'],)
                ).fetchone()['c']
                total_orders.close()
                info = (
                    f"👤 <b>مستخدم</b>\n"
                    f"🆔 ID: <code>{u['user_id']}</code>\n"
                    f"📛 الاسم: {u['first_name'] or 'غير محدد'}\n"
                    f"🔗 يوزر: {uname}\n"
                    f"📦 طلباته: {ord_count}\n"
                    f"📅 انضم: {str(u['joined_at'])[:16]}\n"
                    f"📌 الحالة: {banned}"
                )
                markup = types.InlineKeyboardMarkup()
                markup.add(
                    types.InlineKeyboardButton("🚫 حظر", callback_data=f"admin_quick_ban_{u['user_id']}",
                        style='danger', icon_custom_emoji_id=EMOJI_IDS[14]),
                    types.InlineKeyboardButton("📨 مراسلة", callback_data=f"admin_quick_msg_{u['user_id']}",
                        style='primary', icon_custom_emoji_id=EMOJI_IDS[5])
                )
                bot.send_message(chat_id, info, reply_markup=markup, parse_mode='HTML')
        clear_state(user_id)
        return

    if state == 'admin_delete_order_input':
        if not is_admin(user_id):
            return
        if message.content_type != 'text':
            clear_state(user_id)
            return
        try:
            oid = int(text.strip())
            conn = get_db_connection()
            row = conn.execute('SELECT * FROM orders WHERE id=?', (oid,)).fetchone()
            conn.close()
            if not row:
                bot.send_message(chat_id, "❌ لا يوجد طلب بهذا الرقم.")
                clear_state(user_id)
                return
            set_state(user_id, 'admin_delete_order_confirm', confirm_delete_order_id=oid)
            markup = types.InlineKeyboardMarkup()
            markup.add(
                types.InlineKeyboardButton("🗑 تأكيد الحذف", callback_data=f"admin_confirm_delete_{oid}",
                    style='danger', icon_custom_emoji_id=EMOJI_IDS[9]),
                types.InlineKeyboardButton("❌ إلغاء", callback_data="section_admin",
                    style='primary', icon_custom_emoji_id=E_CANCEL)
            )
            status_map = {'pending': '⏳ معلق', 'accepted': '✅ مقبول', 'rejected': '❌ مرفوض'}
            bot.send_message(chat_id,
                f"⚠️ <b>تأكيد حذف الطلب</b>\n\n"
                f"#{row['id']} | {row['service_name']}\n"
                f"المستخدم: {row['user_id']}\n"
                f"الرقم: {row['target_num']}\n"
                f"الحالة: {status_map.get(row['status'], row['status'])}\n\n"
                f"هل أنت متأكد من الحذف النهائي؟",
                reply_markup=markup, parse_mode='HTML')
        except ValueError:
            bot.send_message(chat_id, "❌ أرسل رقم طلب صحيح.")
        clear_state(user_id)
        return

def try_edit_message_or_caption(chat_id, msg_id, new_text, new_markup=None):
    try:
        bot.edit_message_caption(chat_id, msg_id, caption=new_text, reply_markup=new_markup)
    except Exception:
        try:
            bot.edit_message_text(new_text, chat_id, msg_id, reply_markup=new_markup)
        except Exception:
            bot.send_message(chat_id, new_text, reply_markup=new_markup)

@bot.callback_query_handler(func=lambda call: True)
def handle_callback(call):
    user_id = call.from_user.id
    chat_id = call.message.chat.id
    msg_id = call.message.message_id
    data = call.data
    user_sections = get_user_sections(user_id)
    is_sec_admin = bool(user_sections)

    if check_user_banned(user_id) and not is_admin(user_id):
        bot.answer_callback_query(call.id, "❌ أنت محظور!", show_alert=True)
        return

    if is_maintenance_mode() and not is_admin(user_id) and not is_section_admin_any(user_id):
        bot.answer_callback_query(call.id, get_maintenance_msg()[:200], show_alert=True)
        return

    try:
        bot.answer_callback_query(call.id)
    except Exception:
        pass

    if data == 'noop':
        return

    if data == 'check_subscription':
        is_ok, not_subscribed = check_subscription(user_id)
        if is_ok:
            clear_state(user_id)
            try:
                bot.delete_message(chat_id, msg_id)
            except Exception:
                pass
            send_main_menu(chat_id, user_id)
        else:
            bot.answer_callback_query(call.id, "❌ لم تشترك في جميع القنوات!", show_alert=True)
            try:
                bot.edit_message_reply_markup(chat_id, msg_id,
                                              reply_markup=subscription_markup(not_subscribed))
            except Exception:
                pass
        return

    if data == 'back_main':
        cancel_countdown(user_id)
        clear_state(user_id)
        try:
            bot.delete_message(chat_id, msg_id)
        except Exception:
            pass
        send_main_menu(chat_id, user_id)
        return

    if data == 'section_vodafone':
        custom = get_setting('section_welcome_vodafone', '')
        text_out = custom if custom else "📱 قسم فودافون\n\n✨ اختر الخدمة المطلوبة:"
        send_section_with_image(chat_id, msg_id, 'vodafone', text_out, vodafone_markup())
        return

    if data == 'section_we':
        custom = get_setting('section_welcome_we', '')
        text_out = custom if custom else "🌐 قسم وي\n\n✨ اختر الخدمة المطلوبة:"
        send_section_with_image(chat_id, msg_id, 'we', text_out, we_markup())
        return

    if data == 'we_cards_section':
        try:
            bot.delete_message(chat_id, msg_id)
        except Exception:
            pass
        start_service_flow(chat_id, user_id, 'we_cards')
        return

    if data == 'section_natera':
        custom = get_setting('section_welcome_natera', '')
        text_out = custom if custom else "🧙 قسم النترا\n\n✨ اختر الخدمة المطلوبة:"
        send_section_with_image(chat_id, msg_id, 'natera', text_out, natera_markup())
        return

    if data == 'section_orange':
        custom = get_setting('section_welcome_orange', '')
        text_out = custom if custom else "✨ قسم أورنج\n\n✨ اختر الخدمة المطلوبة:"
        send_section_with_image(chat_id, msg_id, 'orange', text_out, orange_markup())
        return

    if data == 'section_etisalat':
        custom = get_setting('section_welcome_etisalat', '')
        text_out = custom if custom else "📡 قسم اتصالات\n\n✨ اختر الخدمة المطلوبة:"
        send_section_with_image(chat_id, msg_id, 'etisalat', text_out, etisalat_markup())
        return

    if data == 'section_tamween':
        try:
            bot.delete_message(chat_id, msg_id)
        except Exception:
            pass
        start_service_flow(chat_id, user_id, 'tamween')
        return

    if data == 'section_orders':
        try_edit_message_or_caption(chat_id, msg_id, "📋 طلباتي\n\n✨ قائمة طلباتك:", orders_markup())
        return

    if data == 'section_referrals':
        ref_count = get_referral_count(user_id)
        last_ref = get_last_referral(user_id)
        try:
            me = bot.get_me()
            ref_link = f"https://t.me/{me.username}?start={user_id}"
        except Exception:
            ref_link = f"رابطك الخاص: /start {user_id}"
        ref_text = (
            f"👥 قسم الإحالات\n\n"
            f"📊 عدد إحالاتك: {ref_count}\n"
            f"📅 آخر إحالة: {last_ref}\n\n"
            f"🔗 رابط إحالتك:\n{ref_link}\n\n"
            f"💡 شارك الرابط مع أصدقائك\n"
            f"🎁 الإحالات تتيح لك الدفع بالخدمات."
        )
        try_edit_message_or_caption(chat_id, msg_id, ref_text, referrals_markup())
        return

    if data == 'section_support':
        try_edit_message_or_caption(chat_id, msg_id, "🛠 الدعم الفني\n\n✨ اختر نوع الاستفسار:", support_markup())
        return

    if data == 'section_admin':
        if not is_admin(user_id) and not is_section_admin_any(user_id):
            bot.answer_callback_query(call.id, "❌ ليس لديك صلاحية!", show_alert=True)
            return
        if is_sec_admin:
            try_edit_message_or_caption(chat_id, msg_id, "⚙️ لوحة أدمن القسم\n\n✨ اختر الخيار المطلوب:", section_admin_markup())
        else:
            try_edit_message_or_caption(chat_id, msg_id, "⚙️ لوحة التحكم\n\n✨ اختر الخيار المطلوب:", admin_markup())
        return

    if data.startswith('service_'):
        service_key = data[8:]
        if service_key in SERVICES:
            try:
                bot.delete_message(chat_id, msg_id)
            except Exception:
                pass
            start_service_flow(chat_id, user_id, service_key)
        return

    if data.startswith('confirm_order_'):
        service_key = data[14:]
        order_data = get_data(user_id, 'order_data')
        if not order_data:
            return
        cancel_countdown(user_id)

        service = order_data['service']
        order_id = order_data['order_id']
        section_id = order_data['section_id']
        wallet_num = order_data['wallet_num']
        wallet_name = order_data['wallet_name']
        target_num = order_data['target_num']
        price = order_data['price']

        success_text = (
            f"🆕 تم تأكيد الطلب!\n\n"
            f"📋 رقم الطلب: #{order_id}\n"
            f"📋 رقم الطلب في القسم: #{section_id}\n"
            f"📱 الخدمة: {service['service_code']}\n"
            f"📱 رقم المحفظة: {wallet_num}\n"
            f"🏦 اسم المحفظة: {wallet_name}\n"
            f"📞 الرقم المستهدف: {target_num}\n"
            f"💰 المبلغ: {price} جنيه\n\n"
            f"✨ جاري مراجعة طلبك..."
        )
        try:
            bot.edit_message_caption(chat_id, msg_id, caption=success_text)
        except Exception:
            try:
                bot.edit_message_text(success_text, chat_id, msg_id)
            except Exception:
                bot.send_message(chat_id, success_text)

        notify_developer_order(chat_id, user_id, order_data)
        clear_state(user_id)
        return

    if data == 'cancel_order':
        cancel_countdown(user_id)
        clear_state(user_id)
        try:
            bot.edit_message_caption(chat_id, msg_id, caption="❌ تم إلغاء الطلب.")
        except Exception:
            try:
                bot.edit_message_text("❌ تم إلغاء الطلب.", chat_id, msg_id)
            except Exception:
                pass
        send_main_menu(chat_id, user_id)
        return

    if data.startswith('dev_accept_') and not data.startswith('dev_accept_nopost_'):
        if not is_admin(user_id):
            return
        order_id = int(data[11:])
        RATING_OPTIONS = [
            ("⭐⭐⭐⭐⭐ ممتاز", "5"),
            ("⭐⭐⭐⭐ جيد جداً", "4"),
            ("⭐⭐⭐ جيد", "3"),
            ("⭐⭐ مقبول", "2"),
            ("⭐ ضعيف", "1"),
        ]
        markup = types.InlineKeyboardMarkup()
        for label, val in RATING_OPTIONS:
            markup.add(types.InlineKeyboardButton(label, callback_data=f"dev_rate_{order_id}_{val}",
                style='primary', icon_custom_emoji_id=EMOJI_IDS[23]))
        markup.add(types.InlineKeyboardButton("⏭ قبول بدون نشر في قناة الثقة", callback_data=f"dev_accept_nopost_{order_id}",
            style='success', icon_custom_emoji_id=E_CONFIRM))
        bot.send_message(chat_id,
            f"⭐ اختر تقييم الخدمة للطلب #{order_id}\nسيُنشر التقييم في قناة الثقة:",
            reply_markup=markup)
        return

    if data.startswith('dev_accept_nopost_'):
        if not is_admin(user_id):
            return
        order_id = int(data[18:])
        conn = get_db_connection()
        conn.execute("UPDATE orders SET status='accepted' WHERE id=?", (order_id,))
        row = conn.execute('SELECT user_id FROM orders WHERE id=?', (order_id,)).fetchone()
        conn.commit()
        conn.close()
        if row:
            try:
                bot.send_message(row['user_id'], f"✅ تم قبول طلبك #{order_id}! سيتم تنفيذه قريباً.")
            except Exception:
                pass
        try:
            bot.edit_message_reply_markup(chat_id, msg_id, reply_markup=None)
        except Exception:
            pass
        bot.send_message(chat_id, f"✅ تم قبول الطلب #{order_id} بدون نشر في قناة الثقة.")
        return

    if data.startswith('dev_rate_'):
        if not is_admin(user_id):
            return
        parts = data.split('_')
        order_id = int(parts[2])
        rating_val = parts[3]
        RATING_EMOJIS = {'5': '⭐⭐⭐⭐⭐', '4': '⭐⭐⭐⭐', '3': '⭐⭐⭐', '2': '⭐⭐', '1': '⭐'}
        rating_emoji = RATING_EMOJIS.get(rating_val, '⭐⭐⭐⭐⭐')
        conn = get_db_connection()
        conn.execute("UPDATE orders SET status='accepted' WHERE id=?", (order_id,))
        order_row = conn.execute('SELECT * FROM orders WHERE id=?', (order_id,)).fetchone()
        conn.commit()
        conn.close()
        if order_row:
            target_uid = order_row['user_id']
            client_conn = get_db_connection()
            client_row = client_conn.execute('SELECT first_name, username FROM users WHERE user_id=?', (target_uid,)).fetchone()
            client_conn.close()
            if client_row:
                client_name = client_row['first_name'] or client_row['username'] or str(target_uid)
            else:
                client_name = str(target_uid)
            try:
                bot.send_message(target_uid, f"✅ تم قبول طلبك #{order_id}! سيتم تنفيذه قريباً.")
            except Exception:
                pass
            post_to_trust_channel(order_row, client_name, rating_emoji)
        try:
            bot.edit_message_reply_markup(chat_id, msg_id, reply_markup=None)
        except Exception:
            pass
        trust_set = get_setting('trust_channel_id', '')
        if trust_set:
            bot.send_message(chat_id, f"✅ تم قبول الطلب #{order_id} ونُشر في قناة الثقة بتقييم {rating_emoji}")
        else:
            bot.send_message(chat_id, f"✅ تم قبول الطلب #{order_id}\n⚠️ قناة الثقة غير مضبوطة.")
        return

    if data.startswith('dev_reject_'):
        if not is_admin(user_id):
            return
        order_id = int(data[11:])
        conn = get_db_connection()
        conn.execute("UPDATE orders SET status='rejected' WHERE id=?", (order_id,))
        row = conn.execute('SELECT user_id FROM orders WHERE id=?', (order_id,)).fetchone()
        conn.commit()
        conn.close()
        if row:
            try:
                bot.send_message(row['user_id'], f"❌ تم رفض طلبك #{order_id}. للاستفسار راسل الدعم.")
            except Exception:
                pass
        try:
            bot.edit_message_reply_markup(chat_id, msg_id, reply_markup=None)
        except Exception:
            pass
        bot.send_message(chat_id, f"❌ تم رفض الطلب #{order_id}")
        return

    if data.startswith('sec_rate_'):
        parts = data.split('_')
        order_id = int(parts[2])
        rating_val = parts[3]
        RATING_EMOJIS = {'5': '⭐⭐⭐⭐⭐', '4': '⭐⭐⭐⭐', '3': '⭐⭐⭐', '2': '⭐⭐', '1': '⭐'}
        rating_emoji = RATING_EMOJIS.get(rating_val, '⭐⭐⭐⭐⭐')
        try:
            bot.edit_message_reply_markup(chat_id, msg_id, reply_markup=None)
        except Exception:
            pass
        bot.send_message(chat_id,
            f"✅ شكراً على تقييمك!\n"
            f"تقييمك للطلب #{order_id}: {rating_emoji}",
            parse_mode='HTML')
        conn = get_db_connection()
        order_row = conn.execute('SELECT * FROM orders WHERE id = ?', (order_id,)).fetchone()
        client_row = conn.execute('SELECT first_name, username FROM users WHERE user_id = ?',
                                  (user_id,)).fetchone()
        conn.close()
        if order_row:
            client_name = (client_row['first_name'] or client_row['username'] or str(user_id)) if client_row else str(user_id)
            threading.Thread(target=post_delivery_to_trust_channel,
                             args=(order_row, client_name, rating_emoji), daemon=True).start()
        return

    if data.startswith('dev_reply_'):
        if not is_admin(user_id):
            return
        order_id = int(data[10:])
        set_state(user_id, 'admin_reply_order', reply_order_id=order_id)
        bot.send_message(chat_id, "💬 أرسل رسالتك (نص أو صورة أو فيديو) للمستخدم:")
        return

    if data == 'sec_admin_pending':
        orders = get_pending_orders_for_sections(user_sections)
        if not orders:
            bot.send_message(chat_id, "✅ لا توجد طلبات معلقة في قسمك حالياً.")
            return
        bot.send_message(chat_id, f"⏳ الطلبات المعلقة في قسمك ({len(orders)} طلب):")
        for row in orders[:10]:
            row_text = (
                f"📋 طلب #{row['id']}\n"
                f"👤 المستخدم: <code>{row['user_id']}</code>\n"
                f"📱 الخدمة: {row['service_name']}\n"
                f"📱 رقم المحفظة: {row['wallet_num']}\n"
                f"🏦 اسم المحفظة: {row['wallet_name']}\n"
                f"📞 الرقم المستهدف: {row['target_num']}\n"
                f"💰 المبلغ: {row['price']} جنيه\n"
                f"📅 التاريخ: {row['created_at']}"
            )
            m = section_admin_order_markup(row['id'])
            try:
                bot.send_photo(chat_id, row['receipt_file_id'], caption=row_text,
                               reply_markup=m, parse_mode='HTML')
            except Exception:
                bot.send_message(chat_id, row_text, reply_markup=m, parse_mode='HTML')
        return

    if data.startswith('sec_accept_'):
        order_id = int(data[11:])
        conn = get_db_connection()
        conn.execute("UPDATE orders SET status='accepted' WHERE id=?", (order_id,))
        row = conn.execute('SELECT user_id FROM orders WHERE id=?', (order_id,)).fetchone()
        conn.commit()
        conn.close()
        if row:
            try:
                bot.send_message(row['user_id'], f"✅ تم قبول طلبك #{order_id}! سيتم تنفيذه قريباً.")
            except Exception:
                pass
        try:
            bot.edit_message_reply_markup(chat_id, msg_id, reply_markup=None)
        except Exception:
            pass
        bot.send_message(chat_id, f"✅ تم قبول الطلب #{order_id}")
        return

    if data.startswith('sec_reject_'):
        order_id = int(data[11:])
        conn = get_db_connection()
        conn.execute("UPDATE orders SET status='rejected' WHERE id=?", (order_id,))
        row = conn.execute('SELECT user_id FROM orders WHERE id=?', (order_id,)).fetchone()
        conn.commit()
        conn.close()
        if row:
            try:
                bot.send_message(row['user_id'], f"❌ تم رفض طلبك #{order_id}. للاستفسار راسل الدعم.")
            except Exception:
                pass
        try:
            bot.edit_message_reply_markup(chat_id, msg_id, reply_markup=None)
        except Exception:
            pass
        bot.send_message(chat_id, f"❌ تم رفض الطلب #{order_id}")
        return

    if data.startswith('sec_deliver_'):
        order_id = int(data[12:])
        set_state(user_id, 'sec_delivering_order', deliver_order_id=order_id)
        bot.send_message(
            chat_id,
            f"📦 <b>تسليم الطلب #{order_id}</b>\n\n"
            f"أرسل محتوى التسليم للعميل:\n"
            f"(نص، صورة، فيديو، صوت، ملف، إلخ)\n\n"
            f"سيصل للعميل مع إشعار التسليم.",
            parse_mode='HTML'
        )
        return

    if data.startswith('dev_ticket_reply_'):
        if not is_admin(user_id):
            return
        ticket_id = int(data[17:])
        set_state(user_id, 'admin_reply_ticket', reply_ticket_id=ticket_id)
        bot.send_message(chat_id, "💬 أرسل ردك على التذكرة (نص أو صورة أو فيديو):")
        return

    if data in ['support_withdrawal', 'support_inquiry', 'support_suspicious']:
        type_map = {
            'support_withdrawal': 'مشكلة في السحب',
            'support_inquiry': 'استفسار عام',
            'support_suspicious': 'بيانات مشكوك بها'
        }
        ticket_type = type_map[data]
        set_state(user_id, 'support_message', ticket_type=ticket_type, support_text='', support_photos=[])
        try:
            bot.delete_message(chat_id, msg_id)
        except Exception:
            pass
        bot.send_message(
            chat_id,
            f"📞 {ticket_type}\n\n"
            f"✨ اكتب وصف المشكلة أو الاستفسار:\n\n"
            f"يمكنك إرسال صور متعددة ثم اكتب \"تم\" للإنهاء."
        )
        return

    if not is_admin(user_id) and not is_sec_admin:
        return

    if is_sec_admin:
        if not section_admin_can(data):
            bot.answer_callback_query(call.id, "لا يمكنك استخدام هذا الزر 🛡️", show_alert=True)
            return
        if data.startswith('admin_change_cash_sec_'):
            section = data[22:]
            if section not in user_sections:
                bot.answer_callback_query(call.id, "لا يمكنك استخدام هذا الزر 🛡️", show_alert=True)
                return
        if data.startswith('admin_set_price_'):
            skey = data[16:]
            if skey in SERVICES and SERVICES[skey].get('section') not in user_sections:
                bot.answer_callback_query(call.id, "لا يمكنك استخدام هذا الزر 🛡️", show_alert=True)
                return
        if data.startswith('sec_accept_') or data.startswith('sec_reject_'):
            order_id = int(data.split('_')[-1])
            conn = get_db_connection()
            row = conn.execute('SELECT section FROM orders WHERE id=?', (order_id,)).fetchone()
            conn.close()
            if row and row['section'] not in user_sections:
                bot.answer_callback_query(call.id, "❌ هذا الطلب ليس من قسمك!", show_alert=True)
                return

    elif is_admin(user_id) and not is_developer(user_id):
        if not full_admin_can(data):
            bot.answer_callback_query(call.id, "لا يمكنك استخدام هذا الزر 🛡️", show_alert=True)
            return

    if data == 'admin_users':
        bot.send_message(chat_id, f"👥 إجمالي المستخدمين: {get_user_count()}")
        return

    if data == 'admin_stats':
        pending_map = get_pending_orders_by_section()
        total_pending = sum(pending_map.values())
        bot.send_message(
            chat_id,
            f"📊 الإحصائيات\n\n"
            f"👥 المستخدمين: {get_user_count()}\n"
            f"📋 إجمالي الطلبات: {get_all_orders_count()}\n"
            f"⏳ الطلبات المعلقة: {total_pending}\n"
            f"✅ الطلبات المقبولة: {get_accepted_orders_count()}\n"
            f"💳 رقم الكاش العام: {get_setting('global_transfer_num', '01214691014')}"
        )
        return

    if data == 'admin_broadcast':
        set_state(user_id, 'admin_broadcast')
        bot.send_message(chat_id, "📢 أرسل رسالة الإذاعة (نص أو صورة أو فيديو):")
        return

    if data == 'admin_edit_welcome':
        set_state(user_id, 'admin_edit_welcome')
        current = get_setting('welcome_text', '')
        bot.send_message(chat_id, f"✏️ أرسل نص رسالة الترحيب الجديدة:\n\nالحالية:\n{current[:200]}...")
        return

    if data == 'admin_edit_image':
        set_state(user_id, 'admin_edit_image')
        bot.send_message(chat_id, "🖼 أرسل رابط صورة الترحيب الجديدة:")
        return

    if data == 'admin_trust_channel':
        set_state(user_id, 'admin_trust_channel')
        current = get_setting('trust_channel_id', 'غير مضبوط')
        bot.send_message(
            chat_id,
            f"📡 <b>إعداد قناة الثقة</b>\n\n"
            f"الحالية: <code>{current}</code>\n\n"
            f"أرسل الـ ID الخاص بقناة الثقة\n"
            f"مثال: <code>-1001234567890</code>\n\n"
            f"⚠️ تأكد أن البوت مضاف كمشرف في القناة",
            parse_mode='HTML'
        )
        return

    if data == 'admin_setup_trust':
        set_state(user_id, 'admin_trust_channel')
        current = get_setting('trust_channel_id', 'غير مضبوط')
        bot.send_message(
            chat_id,
            f"📡 <b>إعداد قناة الثقة</b>\n\n"
            f"📌 القناة الحالية: <code>{current}</code>\n\n"
            f"📤 أرسل الـ ID الخاص بقناة الثقة:\n"
            f"مثال: <code>-1001234567890</code>",
            parse_mode='HTML'
        )
        return

    if data == 'admin_toggle_sections':
        _ALL_SECTIONS = ['vodafone', 'we', 'natera', 'orange', 'etisalat', 'tamween']
        m = types.InlineKeyboardMarkup()
        for sec in _ALL_SECTIONS:
            disabled = is_section_disabled(sec)
            status   = "⏸ موقوف" if disabled else "✅ شغّال"
            action   = "تشغيل" if disabled else "إيقاف"
            btn_style = 'success' if disabled else 'danger'
            btn_icon  = EMOJI_IDS[0] if disabled else EMOJI_IDS[9]
            m.add(types.InlineKeyboardButton(
                f"{status}  ◀  {SECTION_ARABIC_NAMES[sec]}  — اضغط لـ{action}",
                callback_data=f"admin_toggle_sec_{sec}",
                style=btn_style, icon_custom_emoji_id=btn_icon
            ))
        m.add(types.InlineKeyboardButton("🔙 رجوع", callback_data="section_admin",
            style='success', icon_custom_emoji_id=E_BACK))
        lines = []
        for sec in _ALL_SECTIONS:
            icon = "⏸" if is_section_disabled(sec) else "✅"
            lines.append(f"{icon} {SECTION_ARABIC_NAMES[sec]}")
        txt = "⏸ <b>إيقاف / تشغيل الأقسام</b>\n\n" + "\n".join(lines) + "\n\nاضغط على القسم لتغيير حالته:"
        try:
            bot.edit_message_caption(chat_id, msg_id, caption=txt, reply_markup=m, parse_mode='HTML')
        except Exception:
            try:
                bot.edit_message_text(txt, chat_id, msg_id, reply_markup=m, parse_mode='HTML')
            except Exception:
                bot.send_message(chat_id, txt, reply_markup=m, parse_mode='HTML')
        return

    if data.startswith('admin_toggle_sec_'):
        sec_key  = data[len('admin_toggle_sec_'):]
        disabled = is_section_disabled(sec_key)
        new_val  = '0' if disabled else '1'
        set_setting(f'section_disabled_{sec_key}', new_val)
        sec_name = SECTION_ARABIC_NAMES.get(sec_key, sec_key)
        state_ar = "✅ تم تشغيل" if new_val == '0' else "⏸ تم إيقاف"
        _ALL_SECTIONS = ['vodafone', 'we', 'natera', 'orange', 'etisalat', 'tamween']
        m = types.InlineKeyboardMarkup()
        for sec in _ALL_SECTIONS:
            dis       = is_section_disabled(sec)
            stts      = "⏸ موقوف" if dis else "✅ شغّال"
            act       = "تشغيل"   if dis else "إيقاف"
            btn_style = 'success'  if dis else 'danger'
            btn_icon  = EMOJI_IDS[0] if dis else EMOJI_IDS[9]
            m.add(types.InlineKeyboardButton(
                f"{stts}  ◀  {SECTION_ARABIC_NAMES[sec]}  — اضغط لـ{act}",
                callback_data=f"admin_toggle_sec_{sec}",
                style=btn_style, icon_custom_emoji_id=btn_icon
            ))
        m.add(types.InlineKeyboardButton("🔙 رجوع", callback_data="section_admin",
            style='success', icon_custom_emoji_id=E_BACK))
        lines = []
        for sec in _ALL_SECTIONS:
            icon = "⏸" if is_section_disabled(sec) else "✅"
            lines.append(f"{icon} {SECTION_ARABIC_NAMES[sec]}")
        txt = (
            f"{state_ar} قسم <b>{sec_name}</b> بنجاح!\n\n"
            "⏸ <b>إيقاف / تشغيل الأقسام</b>\n\n"
            + "\n".join(lines)
            + "\n\nاضغط على القسم لتغيير حالته:"
        )
        try:
            bot.edit_message_caption(chat_id, msg_id, caption=txt, reply_markup=m, parse_mode='HTML')
        except Exception:
            try:
                bot.edit_message_text(txt, chat_id, msg_id, reply_markup=m, parse_mode='HTML')
            except Exception:
                bot.send_message(chat_id, txt, reply_markup=m, parse_mode='HTML')
        return

    if data == 'admin_support_account':
        set_state(user_id, 'admin_support_account')
        bot.send_message(chat_id, "👤 أرسل يوزر حساب الدعم الفني:")
        return

    if data == 'admin_subscription':
        markup = types.InlineKeyboardMarkup()
        markup.add(types.InlineKeyboardButton("📢 قناة تليجرام", callback_data="admin_sub_telegram",
            style='primary', icon_custom_emoji_id=E_BCAST))
        markup.add(types.InlineKeyboardButton("🔗 لينك خارجي", callback_data="admin_sub_link",
            style='success', icon_custom_emoji_id=EMOJI_IDS[4]))
        markup.add(types.InlineKeyboardButton("🗑 حذف قناة", callback_data="admin_sub_delete",
            style='danger', icon_custom_emoji_id=EMOJI_IDS[9]))
        markup.add(types.InlineKeyboardButton("🔙 رجوع", callback_data="section_admin",
            style='success', icon_custom_emoji_id=E_BACK))
        bot.send_message(chat_id, "📌 إدارة الاشتراك الإجباري:", reply_markup=markup)
        return

    if data == 'admin_sub_telegram':
        set_state(user_id, 'admin_add_sub_telegram')
        bot.send_message(chat_id, "📢 أرسل يوزر القناة (مثال: @mychannel):")
        return

    if data == 'admin_sub_link':
        set_state(user_id, 'admin_add_sub_link')
        bot.send_message(chat_id, "🔗 أرسل رابط القناة أو الصفحة:")
        return

    if data == 'admin_sub_delete':
        subs = get_subscriptions()
        if not subs:
            bot.send_message(chat_id, "❌ لا توجد قنوات مضافة.")
            return
        markup = types.InlineKeyboardMarkup()
        for sub in subs:
            markup.add(types.InlineKeyboardButton(
                f"🗑 {sub['channel_name']}",
                callback_data=f"admin_del_sub_{sub['id']}",
                style='danger', icon_custom_emoji_id=EMOJI_IDS[9]
            ))
        markup.add(types.InlineKeyboardButton("🔙 رجوع", callback_data="admin_subscription",
            style='success', icon_custom_emoji_id=E_BACK))
        bot.send_message(chat_id, "🗑 اختر القناة للحذف:", reply_markup=markup)
        return

    if data.startswith('admin_del_sub_'):
        sub_id = int(data[14:])
        conn = get_db_connection()
        row = conn.execute('SELECT channel_name FROM subscriptions WHERE id=?', (sub_id,)).fetchone()
        conn.close()
        name = row['channel_name'] if row else str(sub_id)
        markup = types.InlineKeyboardMarkup()
        markup.add(
            types.InlineKeyboardButton("✅ تأكيد الحذف", callback_data=f"admin_confirm_del_sub_{sub_id}",
                style='danger', icon_custom_emoji_id=EMOJI_IDS[9]),
            types.InlineKeyboardButton("❌ إلغاء", callback_data="admin_subscription",
                style='success', icon_custom_emoji_id=E_CANCEL)
        )
        bot.send_message(chat_id, f"هل تريد حذف قناة '{name}'؟", reply_markup=markup)
        return

    if data.startswith('admin_confirm_del_sub_'):
        sub_id = int(data[22:])
        conn = get_db_connection()
        conn.execute('DELETE FROM subscriptions WHERE id=?', (sub_id,))
        conn.commit()
        conn.close()
        bot.send_message(chat_id, "✅ تم حذف القناة من الاشتراك الإجباري.")
        return

    if data == 'admin_pending':
        pending = get_pending_orders_by_section()
        section_labels = {
            'orange': 'أورنج',
            'Etisalat_data': 'اتصالات',
            'we': 'وي',
            'we_data': 'وي بطايق',
            'we_open_cache': 'وي فتح كاشات',
            'we_cards_voda': 'وي بطايق فودافون',
            'we_cards_we': 'وي بطايق وي',
            'we_cards_etis': 'وي بطايق اتصالات',
            'we_cards_orange': 'وي بطايق أورنج',
            'we_cards_natera': 'وي بطايق نترا',
            'we_cards_tamween': 'وي بطايق تموين',
            'vodafone_data': 'فودافون',
            'vodafone_vip': 'فودافون مميز',
            'vodafone_ownership': 'فودافون ملكية',
            'tamween': 'تموين',
            'natera': 'نترا',
        }
        text_out = "⏳ الطلبات المعلقة بالأقسام:\n\n"
        markup = types.InlineKeyboardMarkup()
        for code, cnt in pending.items():
            label = section_labels.get(code, code)
            text_out += f"{label}: {cnt} طلب معلق\n"
            markup.add(types.InlineKeyboardButton(
                f"{label} ({cnt} معلق)",
                callback_data=f"admin_view_pending_section_{code}",
                style='primary', icon_custom_emoji_id=EMOJI_IDS[19]
            ))
        markup.add(types.InlineKeyboardButton("🔙 رجوع", callback_data="section_admin",
            style='success', icon_custom_emoji_id=E_BACK))
        bot.send_message(chat_id, text_out, reply_markup=markup)
        return

    if data.startswith('admin_view_pending_section_'):
        code = data[27:]
        conn = get_db_connection()
        rows = conn.execute(
            "SELECT * FROM orders WHERE service_code=? AND status='pending' ORDER BY id DESC LIMIT 10",
            (code,)
        ).fetchall()
        conn.close()
        if not rows:
            bot.send_message(chat_id, "❌ لا توجد طلبات معلقة.")
            return
        for row in rows:
            row_text = (
                f"📋 طلب #{row['id']}\n"
                f"👤 المستخدم: {row['user_id']}\n"
                f"📱 الخدمة: {row['service_name']}\n"
                f"📱 رقم المحفظة: {row['wallet_num']}\n"
                f"🏦 اسم المحفظة: {row['wallet_name']}\n"
                f"📞 الرقم المستهدف: {row['target_num']}\n"
                f"💰 المبلغ: {row['price']} جنيه\n"
                f"📅 التاريخ: {row['created_at']}"
            )
            m = developer_order_markup(row['id'])
            try:
                bot.send_photo(chat_id, row['receipt_file_id'], caption=row_text, reply_markup=m)
            except Exception:
                bot.send_message(chat_id, row_text, reply_markup=m)
        return

    if data == 'admin_admins':
        conn = get_db_connection()
        admins = conn.execute('SELECT * FROM admins').fetchall()
        conn.close()
        markup = types.InlineKeyboardMarkup()
        for admin in admins:
            name = admin['username'] or str(admin['user_id'])
            row_btns = [types.InlineKeyboardButton(f"👤 {name}", callback_data="noop")]
            if admin['user_id'] != DEVELOPER_ID:
                row_btns.append(
                    types.InlineKeyboardButton("🗑 حذف", callback_data=f"admin_remove_admin_{admin['user_id']}",
                        style='danger', icon_custom_emoji_id=EMOJI_IDS[9])
                )
            markup.add(*row_btns)
        markup.add(types.InlineKeyboardButton("➕ إضافة مشرف", callback_data="admin_add_admin",
            style='success', icon_custom_emoji_id=EMOJI_IDS[7]))
        markup.add(types.InlineKeyboardButton("🔙 رجوع", callback_data="section_admin",
            style='primary', icon_custom_emoji_id=E_BACK))
        bot.send_message(chat_id, "🛡 قسم إدارة المشرفين:", reply_markup=markup)
        return

    if data == 'admin_add_admin':
        set_state(user_id, 'admin_add_admin')
        bot.send_message(chat_id, "➕ أرسل يوزر أو ID المشرف الجديد:")
        return

    if data.startswith('admin_remove_admin_'):
        admin_uid = int(data[19:])
        if admin_uid == DEVELOPER_ID:
            bot.answer_callback_query(call.id, "❌ لا يمكن حذف المطور!", show_alert=True)
            return
        conn = get_db_connection()
        conn.execute('DELETE FROM admins WHERE user_id=?', (admin_uid,))
        conn.commit()
        conn.close()
        bot.send_message(chat_id, f"✅ تم حذف المشرف {admin_uid}")
        return

    if data == 'admin_ban':
        set_state(user_id, 'admin_ban_id')
        bot.send_message(chat_id, "🚫 أرسل الـ ID الخاص بالمستخدم المراد حظره:")
        return

    if data == 'admin_unban':
        set_state(user_id, 'admin_unban_id')
        bot.send_message(chat_id, "✅ أرسل الـ ID الخاص بالمستخدم لفك حظره:")
        return

    if data == 'admin_banned_list':
        banned = get_banned_users()
        if not banned:
            bot.send_message(chat_id, "✅ لا يوجد مستخدمون محظورون حالياً.")
            return
        lines = ["📋 <b>قائمة المحظورين:</b>\n"]
        for b in banned:
            name = b['first_name'] or 'بدون اسم'
            uname = f"@{b['username']}" if b['username'] else 'بدون يوزر'
            lines.append(f"• {name} | {uname} | <code>{b['user_id']}</code>")
        markup = types.InlineKeyboardMarkup()
        for b in banned:
            markup.add(types.InlineKeyboardButton(
                f"✅ فك حظر {b['user_id']}",
                callback_data=f"admin_quick_unban_{b['user_id']}",
                style='success', icon_custom_emoji_id=EMOJI_IDS[0]))
        bot.send_message(chat_id, '\n'.join(lines), reply_markup=markup, parse_mode='HTML')
        return

    if data == 'admin_msg_user':
        set_state(user_id, 'admin_msg_user_id')
        bot.send_message(chat_id, "📨 أرسل الـ ID الخاص بالمستخدم الذي تريد مراسلته:")
        return

    if data == 'admin_search_user':
        set_state(user_id, 'admin_search_user_id')
        bot.send_message(chat_id, "🔍 أرسل الـ ID الخاص بالمستخدم للبحث عنه:")
        return

    if data == 'admin_change_price':
        markup = types.InlineKeyboardMarkup()
        for skey, svc in SERVICES.items():
            if is_sec_admin and svc.get('section') not in user_sections:
                continue
            current_price = get_service_price(skey)
            markup.add(types.InlineKeyboardButton(
                f"{svc['emoji']} {svc['name']} | {current_price} جنيه",
                callback_data=f"admin_set_price_{skey}",
                style='primary', icon_custom_emoji_id=EMOJI_IDS[17]))
        markup.add(types.InlineKeyboardButton("🔙 رجوع", callback_data="section_admin",
            style='danger', icon_custom_emoji_id=E_BACK))
        bot.send_message(chat_id, "💲 اختر الخدمة لتغيير سعرها:", reply_markup=markup)
        return

    if data.startswith('admin_set_price_'):
        skey = data[16:]
        if skey in SERVICES:
            set_state(user_id, 'admin_change_price_val', price_service_key=skey)
            current = get_service_price(skey)
            bot.send_message(chat_id,
                f"💲 السعر الحالي لـ {SERVICES[skey]['name']}: {current} جنيه\n"
                f"✏️ أرسل السعر الجديد (بالأرقام فقط):")
        return

    if data == 'admin_section_admin':
        sections = {
            'vodafone': 'فودافون', 'we': 'وي', 'natera': 'النترا',
            'orange': 'أورنج', 'etisalat': 'اتصالات', 'tamween': 'تموين'
        }
        section_emojis = {
            'vodafone': E_VODAFONE, 'we': E_WE, 'natera': E_NATERA,
            'orange': E_ORANGE, 'etisalat': E_ETISALAT, 'tamween': E_TAMWEEN
        }
        markup = types.InlineKeyboardMarkup()
        for skey, sname in sections.items():
            conn = get_db_connection()
            cnt = conn.execute('SELECT COUNT(*) as c FROM section_admins WHERE section=?', (skey,)).fetchone()['c']
            conn.close()
            markup.add(types.InlineKeyboardButton(
                f"{sname} ({cnt} ادمن)",
                callback_data=f"admin_sec_admin_pick_{skey}",
                style='primary', icon_custom_emoji_id=section_emojis.get(skey, EMOJI_IDS[8])
            ))
        markup.add(types.InlineKeyboardButton("🔙 رجوع", callback_data="section_admin",
            style='danger', icon_custom_emoji_id=E_BACK))
        bot.send_message(chat_id, "🗂 اختر القسم لإضافة ادمن له:", reply_markup=markup)
        return

    if data.startswith('admin_sec_admin_pick_'):
        section = data[21:]
        sections = {
            'vodafone': 'فودافون', 'we': 'وي', 'natera': 'النترا',
            'orange': 'أورنج', 'etisalat': 'اتصالات', 'tamween': 'تموين'
        }
        sname = sections.get(section, section)
        conn = get_db_connection()
        sec_admins = conn.execute('SELECT * FROM section_admins WHERE section=?', (section,)).fetchall()
        conn.close()
        markup = types.InlineKeyboardMarkup()
        for sa in sec_admins:
            markup.add(
                types.InlineKeyboardButton(f"👤 {sa['user_id']}", callback_data="noop"),
                types.InlineKeyboardButton("🗑 إزالة", callback_data=f"admin_rem_sec_admin_{sa['id']}",
                    style='danger', icon_custom_emoji_id=EMOJI_IDS[9])
            )
        markup.add(types.InlineKeyboardButton(
            f"➕ إضافة ادمن لقسم {sname}",
            callback_data=f"admin_add_sec_admin_{section}",
            style='success', icon_custom_emoji_id=EMOJI_IDS[7]))
        markup.add(types.InlineKeyboardButton("🔙 رجوع", callback_data="admin_section_admin",
            style='danger', icon_custom_emoji_id=E_BACK))
        text_out = f"🗂 مشرفو قسم {sname}:\n\nعدد المشرفين: {len(sec_admins)}"
        bot.send_message(chat_id, text_out, reply_markup=markup)
        return

    if data.startswith('admin_add_sec_admin_'):
        section = data[20:]
        set_state(user_id, 'admin_add_section_admin_id', sec_admin_section=section)
        sections = {
            'vodafone': 'فودافون', 'we': 'وي', 'natera': 'النترا',
            'orange': 'أورنج', 'etisalat': 'اتصالات', 'tamween': 'تموين'
        }
        bot.send_message(chat_id,
            f"➕ أرسل الـ ID الخاص بالشخص لتعيينه مشرفاً على قسم {sections.get(section, section)}:")
        return

    if data.startswith('admin_rem_sec_admin_'):
        sa_id = int(data[20:])
        conn = get_db_connection()
        conn.execute('DELETE FROM section_admins WHERE id=?', (sa_id,))
        conn.commit()
        conn.close()
        bot.send_message(chat_id, "✅ تم إزالة ادمن القسم.")
        return

    if data == 'admin_accepted_orders':
        conn = get_db_connection()
        accepted = conn.execute(
            "SELECT * FROM orders WHERE status='accepted' ORDER BY id DESC LIMIT 20"
        ).fetchall()
        conn.close()
        if not accepted:
            bot.send_message(chat_id, "📭 لا توجد طلبات مقبولة حتى الآن.")
            return
        lines = [f"✅ <b>آخر {len(accepted)} طلباً مقبولاً:</b>\n"]
        for o in accepted:
            lines.append(
                f"• #{o['id']} | {o['service_name']} | {o['target_num']} | {o['price']} جنيه | {o['created_at'][:10]}"
            )
        bot.send_message(chat_id, '\n'.join(lines), parse_mode='HTML')
        return

    if data == 'admin_view_order':
        set_state(user_id, 'admin_view_order_id')
        bot.send_message(chat_id, "🔎 أرسل رقم الطلب الذي تريد عرضه:")
        return

    if data.startswith('admin_show_receipt_'):
        oid = int(data[19:])
        conn = get_db_connection()
        row = conn.execute('SELECT receipt_file_id FROM orders WHERE id=?', (oid,)).fetchone()
        conn.close()
        if row and row['receipt_file_id']:
            try:
                bot.send_photo(chat_id, row['receipt_file_id'], caption=f"📤 إيصال الطلب #{oid}")
            except Exception:
                bot.send_message(chat_id, f"❌ تعذر إرسال الإيصال.")
        else:
            bot.send_message(chat_id, "❌ لا يوجد إيصال لهذا الطلب.")
        return

    if data.startswith('admin_quick_ban_'):
        target = int(data[16:])
        conn = get_db_connection()
        conn.execute('UPDATE users SET is_banned = 1 WHERE user_id = ?', (target,))
        conn.commit()
        conn.close()
        bot.answer_callback_query(call.id, f"✅ تم حظر {target}", show_alert=True)
        try:
            bot.send_message(target, "🚫 تم حظرك من البوت.")
        except Exception:
            pass
        return

    if data.startswith('admin_quick_unban_'):
        target = int(data[18:])
        conn = get_db_connection()
        conn.execute('UPDATE users SET is_banned = 0 WHERE user_id = ?', (target,))
        conn.commit()
        conn.close()
        bot.answer_callback_query(call.id, f"✅ تم فك حظر {target}", show_alert=True)
        try:
            bot.send_message(target, "✅ تم رفع الحظر، يمكنك استخدام البوت مجدداً.")
        except Exception:
            pass
        return

    if data.startswith('admin_quick_msg_'):
        target = int(data[16:])
        set_state(user_id, 'admin_msg_user_text', msg_target_id=target)
        bot.send_message(chat_id, f"✏️ أرسل الرسالة للمستخدم {target}:")
        return

    if data == 'admin_add_section':
        set_state(user_id, 'admin_add_section_name')
        bot.send_message(chat_id, "➕ أرسل اسم القسم الجديد:")
        return

    if data == 'admin_sec_pos_above':
        set_state(user_id, 'admin_add_section_welcome', section_position='above')
        bot.send_message(chat_id, "✏️ أرسل رسالة الترحيب للقسم الجديد (أرسل '-' لتخطي):")
        return

    if data == 'admin_sec_pos_below':
        set_state(user_id, 'admin_add_section_welcome', section_position='below')
        bot.send_message(chat_id, "✏️ أرسل رسالة الترحيب للقسم الجديد (أرسل '-' لتخطي):")
        return

    if data == 'admin_manage_sections':
        conn = get_db_connection()
        dyn_sections = conn.execute('SELECT * FROM dynamic_sections').fetchall()
        conn.close()
        markup = types.InlineKeyboardMarkup()
        static_secs = ['فودافون', 'وي', 'النترا', 'أورنج', 'اتصالات', 'تموين']
        for s in static_secs:
            markup.add(types.InlineKeyboardButton(f"📂 {s} (ثابت)", callback_data="noop",
                style='primary', icon_custom_emoji_id=EMOJI_IDS[8]))
        for sec in dyn_sections:
            locked_icon = "🔒" if sec['is_locked'] else "🔓"
            markup.add(
                types.InlineKeyboardButton(f"📂 {sec['section_name']}", callback_data="noop",
                    style='primary', icon_custom_emoji_id=EMOJI_IDS[8]),
                types.InlineKeyboardButton(locked_icon, callback_data=f"admin_lock_section_{sec['id']}",
                    style='success', icon_custom_emoji_id=EMOJI_IDS[15]),
                types.InlineKeyboardButton("🗑", callback_data=f"admin_delete_section_{sec['id']}",
                    style='danger', icon_custom_emoji_id=EMOJI_IDS[9])
            )
        markup.add(types.InlineKeyboardButton("🔙 رجوع", callback_data="section_admin",
            style='success', icon_custom_emoji_id=E_BACK))
        bot.send_message(chat_id, "📂 إدارة الأقسام:", reply_markup=markup)
        return

    if data.startswith('admin_lock_section_'):
        sec_id = int(data[19:])
        conn = get_db_connection()
        row = conn.execute('SELECT is_locked FROM dynamic_sections WHERE id=?', (sec_id,)).fetchone()
        if row:
            new_lock = 0 if row['is_locked'] else 1
            conn.execute('UPDATE dynamic_sections SET is_locked=? WHERE id=?', (new_lock, sec_id))
            conn.commit()
            status = "مغلق 🔒" if new_lock else "مفتوح 🔓"
            bot.send_message(chat_id, f"✅ تم تغيير حالة القسم إلى: {status}")
        conn.close()
        return

    if data.startswith('admin_delete_section_'):
        sec_id = int(data[21:])
        markup = types.InlineKeyboardMarkup()
        markup.add(
            types.InlineKeyboardButton("✅ تأكيد", callback_data=f"admin_confirm_del_section_{sec_id}",
                style='danger', icon_custom_emoji_id=EMOJI_IDS[9]),
            types.InlineKeyboardButton("❌ إلغاء", callback_data="admin_manage_sections",
                style='success', icon_custom_emoji_id=E_CANCEL)
        )
        bot.send_message(chat_id, "⚠️ هل تريد حذف هذا القسم نهائياً؟", reply_markup=markup)
        return

    if data.startswith('admin_confirm_del_section_'):
        sec_id = int(data[26:])
        conn = get_db_connection()
        conn.execute('DELETE FROM dynamic_sections WHERE id=?', (sec_id,))
        conn.execute('DELETE FROM dynamic_buttons WHERE section_id=?', (sec_id,))
        conn.commit()
        conn.close()
        bot.send_message(chat_id, "✅ تم حذف القسم.")
        return

    if data == 'admin_edit_section_welcome':
        sections = {
            'vodafone': 'فودافون', 'we': 'وي', 'natera': 'النترا',
            'orange': 'أورنج', 'etisalat': 'اتصالات', 'tamween': 'تموين'
        }
        markup = types.InlineKeyboardMarkup()
        for k, v in sections.items():
            markup.add(types.InlineKeyboardButton(v, callback_data=f"admin_edit_sec_welcome_{k}",
                style='primary', icon_custom_emoji_id=EMOJI_IDS[18]))
        markup.add(types.InlineKeyboardButton("🔙 رجوع", callback_data="section_admin",
            style='success', icon_custom_emoji_id=E_BACK))
        bot.send_message(chat_id, "✏️ اختر القسم لتغيير رسالة الترحيب:", reply_markup=markup)
        return

    if data.startswith('admin_edit_sec_welcome_'):
        section_key = data[23:]
        set_state(user_id, 'admin_edit_sec_welcome', editing_section=section_key)
        bot.send_message(chat_id, f"✏️ أرسل رسالة الترحيب الجديدة لقسم {section_key}:")
        return

    if data == 'admin_edit_button_welcome':
        sections = {
            'vodafone': 'فودافون', 'we': 'وي', 'natera': 'النترا',
            'orange': 'أورنج', 'etisalat': 'اتصالات', 'tamween': 'تموين'
        }
        markup = types.InlineKeyboardMarkup()
        for k, v in sections.items():
            markup.add(types.InlineKeyboardButton(v, callback_data=f"admin_btn_sec_{k}",
                style='primary', icon_custom_emoji_id=EMOJI_IDS[18]))
        markup.add(types.InlineKeyboardButton("🔙 رجوع", callback_data="section_admin",
            style='success', icon_custom_emoji_id=E_BACK))
        bot.send_message(chat_id, "✏️ اختر القسم:", reply_markup=markup)
        return

    if data.startswith('admin_btn_sec_'):
        section_key = data[14:]
        section_services = {k: v for k, v in SERVICES.items() if v['section'] == section_key}
        markup = types.InlineKeyboardMarkup()
        for k, svc in section_services.items():
            markup.add(types.InlineKeyboardButton(svc['name'], callback_data=f"admin_edit_btn_welcome_{k}",
                style='primary', icon_custom_emoji_id=EMOJI_IDS[18]))
        markup.add(types.InlineKeyboardButton("🔙 رجوع", callback_data="admin_edit_button_welcome",
            style='success', icon_custom_emoji_id=E_BACK))
        bot.send_message(chat_id, "✏️ اختر الخدمة:", reply_markup=markup)
        return

    if data.startswith('admin_edit_btn_welcome_'):
        service_key = data[23:]
        set_state(user_id, 'admin_edit_btn_welcome', editing_service=service_key)
        bot.send_message(chat_id, f"✏️ أرسل رسالة الترحيب الجديدة للخدمة:")
        return

    if data == 'admin_change_cash':
        sections = {
            'vodafone': ('فودافون', '01214691014'),
            'we': ('وي', '01214691014'),
            'natera': ('النترا', '01559376830'),
            'orange': ('أورنج', '01559376830'),
            'etisalat': ('اتصالات', '01214691014'),
            'tamween': ('تموين', '01214691014'),
        }
        markup = types.InlineKeyboardMarkup()
        for k, (name, default) in sections.items():
            if is_sec_admin and k not in user_sections:
                continue
            current = get_setting(f'cash_{k}', default)
            markup.add(types.InlineKeyboardButton(f"{name} | {current}", callback_data=f"admin_change_cash_sec_{k}",
                style='primary', icon_custom_emoji_id=EMOJI_IDS[16]))
        markup.add(types.InlineKeyboardButton("🔙 رجوع", callback_data="section_admin",
            style='success', icon_custom_emoji_id=E_BACK))
        bot.send_message(chat_id, "💰 اختر القسم لتغيير رقم الكاش:", reply_markup=markup)
        return

    if data.startswith('admin_change_cash_sec_'):
        section = data[22:]
        set_state(user_id, 'admin_change_cash', cash_section=section)
        current = get_setting(f'cash_{section}', '')
        bot.send_message(chat_id, f"💰 رقم الكاش الحالي: {current}\nأرسل رقم الكاش الجديد:")
        return

    if data == 'admin_section_images':
        sections = {
            'main': 'الرئيسية',
            'vodafone': 'فودافون',
            'we': 'وي',
            'natera': 'النترا',
            'orange': 'أورنج',
            'etisalat': 'اتصالات',
            'tamween': 'تموين',
        }
        markup = types.InlineKeyboardMarkup()
        for k, v in sections.items():
            current_img = get_setting(f'image_{k}', '')
            has_icon = '🖼' if current_img else '⬜'
            markup.add(types.InlineKeyboardButton(
                f"{has_icon} {v}",
                callback_data=f"admin_set_img_{k}",
                style='primary', icon_custom_emoji_id=EMOJI_IDS[3]
            ))
        markup.add(types.InlineKeyboardButton("🔙 رجوع", callback_data="section_admin",
            style='success', icon_custom_emoji_id=E_BACK))
        bot.send_message(
            chat_id,
            "🖼 <b>إدارة صور الأقسام</b>\n\n"
            "🖼 = لديه صورة مخصصة\n"
            "⬜ = يستخدم الصورة الافتراضية\n\n"
            "اختر القسم لتغيير صورته:",
            reply_markup=markup, parse_mode='HTML'
        )
        return

    if data.startswith('admin_set_img_'):
        section_key = data[14:]
        section_names = {
            'main': 'الرئيسية',
            'vodafone': 'فودافون', 'we': 'وي', 'natera': 'النترا',
            'orange': 'أورنج', 'etisalat': 'اتصالات', 'tamween': 'تموين',
        }
        sname = section_names.get(section_key, section_key)
        current = get_setting(f'image_{section_key}', 'غير محدد')
        set_state(user_id, 'admin_set_section_image', section_image_key=section_key)
        markup = types.InlineKeyboardMarkup()
        if current != 'غير محدد':
            markup.add(types.InlineKeyboardButton(
                "🗑 حذف الصورة المخصصة",
                callback_data=f"admin_del_img_{section_key}"
            ))
        bot.send_message(
            chat_id,
            f"🖼 تغيير صورة قسم <b>{sname}</b>\n\n"
            f"الحالية: {current}\n\n"
            f"أرسل رابط الصورة الجديدة:",
            reply_markup=markup, parse_mode='HTML'
        )
        return

    if data.startswith('admin_del_img_'):
        section_key = data[14:]
        set_setting(f'image_{section_key}', '')
        section_names = {
            'main': 'الرئيسية', 'vodafone': 'فودافون', 'we': 'وي', 'natera': 'النترا',
            'orange': 'أورنج', 'etisalat': 'اتصالات', 'tamween': 'تموين',
        }
        sname = section_names.get(section_key, section_key)
        bot.send_message(chat_id, f"✅ تم حذف الصورة المخصصة لقسم {sname}. سيتم استخدام الافتراضية.")
        clear_state(user_id)
        return

    if data == 'admin_colors':
        sections = ['فودافون', 'وي', 'النترا', 'أورنج', 'اتصالات', 'تموين']
        markup = types.InlineKeyboardMarkup()
        for section in sections:
            markup.add(
                types.InlineKeyboardButton(section, callback_data="noop",
                    style='primary', icon_custom_emoji_id=EMOJI_IDS[8]),
                types.InlineKeyboardButton("🔴", callback_data=f"admin_color_{section}_red",
                    style='danger', icon_custom_emoji_id=EMOJI_IDS[14]),
                types.InlineKeyboardButton("🟢", callback_data=f"admin_color_{section}_green",
                    style='success', icon_custom_emoji_id=EMOJI_IDS[0]),
                types.InlineKeyboardButton("🔵", callback_data=f"admin_color_{section}_blue",
                    style='primary', icon_custom_emoji_id=EMOJI_IDS[4])
            )
        markup.add(types.InlineKeyboardButton("🔙 رجوع", callback_data="section_admin",
            style='success', icon_custom_emoji_id=E_BACK))
        bot.send_message(chat_id, "🎨 تغيير لون الأقسام والأزرار:", reply_markup=markup)
        return

    if data.startswith('admin_color_'):
        parts = data.split('_')
        color = parts[-1]
        section_name = '_'.join(parts[2:-1])
        color_emoji = {'red': '🔴', 'green': '🟢', 'blue': '🔵'}.get(color, '')
        set_setting(f'color_section_{section_name}', color)
        bot.send_message(chat_id, f"✅ تم تغيير لون {section_name} إلى {color_emoji}")
        return

    if data == 'admin_emoji_guide':
        bot.send_message(chat_id,
            "✨ <b>دليل الإيموجي</b>\n\n"
            "يمكنك استخدام الإيموجي العادية في نصوصك وستُحوَّل تلقائياً للنسخة المميزة.\n\n"
            "مثال: ✅ 📱 💰 🔑 🛡 📊",
            parse_mode='HTML')
        return

    if data == 'admin_maintenance_toggle':
        if not is_admin(user_id):
            return
        if is_maintenance_mode():
            set_setting('maintenance_mode', '0')
            bot.send_message(chat_id, "🟢 تم تشغيل البوت. وضع الصيانة انتهى!")
        else:
            markup = types.InlineKeyboardMarkup()
            markup.add(
                types.InlineKeyboardButton("📝 تخصيص رسالة الصيانة", callback_data="admin_maintenance_custom_msg",
                    style='primary', icon_custom_emoji_id=EMOJI_IDS[18]),
                types.InlineKeyboardButton("⚡ تفعيل فوري", callback_data="admin_maintenance_activate_now",
                    style='danger', icon_custom_emoji_id=EMOJI_IDS[14])
            )
            markup.add(types.InlineKeyboardButton("❌ إلغاء", callback_data="section_admin",
                style='success', icon_custom_emoji_id=E_CANCEL))
            bot.send_message(chat_id,
                "🔴 وضع الصيانة\n\n"
                "عند التفعيل، سيظهر للمستخدمين رسالة الصيانة ولن يتمكنوا من استخدام البوت.\n\n"
                "الرسالة الحالية:\n" + get_maintenance_msg(),
                reply_markup=markup)
        return

    if data == 'admin_maintenance_activate_now':
        set_setting('maintenance_mode', '1')
        bot.send_message(chat_id, "🔴 تم تفعيل وضع الصيانة!")
        return

    if data == 'admin_maintenance_custom_msg':
        set_state(user_id, 'admin_maintenance_msg_input')
        bot.send_message(chat_id, "✏️ أرسل رسالة الصيانة الجديدة (ستُفعَّل الصيانة بعد إرسالها):")
        return

    if data == 'admin_detailed_stats':
        today = datetime.now().strftime('%Y-%m-%d')
        month = datetime.now().strftime('%Y-%m')
        daily_inc = get_daily_income()
        monthly_inc = get_monthly_income()
        today_orders = get_today_orders_count()
        new_users = get_new_users_today()
        rej_rate = get_rejection_rate()
        top_svcs = get_top_services(5)
        pending_map = get_pending_orders_by_section()
        total_pending = sum(pending_map.values())

        top_lines = ""
        for i, svc in enumerate(top_svcs, 1):
            top_lines += f"  {i}. {svc['service_name']}: {svc['cnt']} طلب\n"
        if not top_lines:
            top_lines = "  لا توجد بيانات بعد\n"

        stats_text = (
            f"📈 <b>الإحصائيات التفصيلية</b>\n\n"
            f"━━━━ اليوم ({today}) ━━━━\n"
            f"📦 طلبات اليوم: {today_orders}\n"
            f"💰 دخل اليوم: {daily_inc} جنيه\n"
            f"👤 مستخدمون جدد: {new_users}\n\n"
            f"━━━━ الشهر الحالي ({month}) ━━━━\n"
            f"💰 الدخل الشهري: {monthly_inc} جنيه\n\n"
            f"━━━━ الإجمالي ━━━━\n"
            f"👥 إجمالي المستخدمين: {get_user_count()}\n"
            f"📋 إجمالي الطلبات: {get_all_orders_count()}\n"
            f"✅ الطلبات المقبولة: {get_accepted_orders_count()}\n"
            f"⏳ الطلبات المعلقة: {total_pending}\n"
            f"❌ نسبة الرفض: {rej_rate}%\n\n"
            f"━━━━ أكثر الخدمات طلباً ━━━━\n"
            f"{top_lines}"
        )
        markup = types.InlineKeyboardMarkup()
        markup.add(types.InlineKeyboardButton("🔙 رجوع", callback_data="section_admin",
            style='primary', icon_custom_emoji_id=E_BACK))
        bot.send_message(chat_id, stats_text, reply_markup=markup, parse_mode='HTML')
        return

    if data == 'admin_advanced_search':
        set_state(user_id, 'admin_advanced_search_input')
        bot.send_message(chat_id,
            "🔍 <b>البحث المتقدم في الطلبات</b>\n\n"
            "أرسل:\n"
            "• رقم المحفظة\n"
            "• الرقم المستهدف\n"
            "• أي جزء من الرقم\n\n"
            "مثال: <code>010</code> أو <code>012</code>",
            parse_mode='HTML')
        return

    if data == 'admin_export_orders':
        markup = types.InlineKeyboardMarkup()
        markup.add(types.InlineKeyboardButton("📤 تصدير الكل", callback_data="admin_export_section_all",
            style='primary', icon_custom_emoji_id=EMOJI_IDS[11]))
        markup.add(
            types.InlineKeyboardButton("✅ المقبولة فقط", callback_data="admin_export_section_accepted",
                style='success', icon_custom_emoji_id=E_CONFIRM),
            types.InlineKeyboardButton("❌ المرفوضة فقط", callback_data="admin_export_section_rejected",
                style='danger', icon_custom_emoji_id=E_CANCEL)
        )
        markup.add(types.InlineKeyboardButton("⏳ المعلقة فقط", callback_data="admin_export_section_pending",
            style='primary', icon_custom_emoji_id=EMOJI_IDS[19]))
        markup.add(types.InlineKeyboardButton("🔙 رجوع", callback_data="section_admin",
            style='success', icon_custom_emoji_id=E_BACK))
        bot.send_message(chat_id, "📤 اختر نوع الطلبات للتصدير:", reply_markup=markup)
        return

    if data.startswith('admin_export_section_'):
        export_type = data[21:]
        conn = get_db_connection()
        if export_type == 'all':
            rows = conn.execute("SELECT * FROM orders ORDER BY id DESC").fetchall()
            label = "الكل"
        elif export_type == 'accepted':
            rows = conn.execute("SELECT * FROM orders WHERE status='accepted' ORDER BY id DESC").fetchall()
            label = "المقبولة"
        elif export_type == 'rejected':
            rows = conn.execute("SELECT * FROM orders WHERE status='rejected' ORDER BY id DESC").fetchall()
            label = "المرفوضة"
        elif export_type == 'pending':
            rows = conn.execute("SELECT * FROM orders WHERE status='pending' ORDER BY id DESC").fetchall()
            label = "المعلقة"
        else:
            conn.close()
            return
        conn.close()

        if not rows:
            bot.send_message(chat_id, f"❌ لا توجد طلبات ({label})")
            return

        status_map = {'pending': 'معلق', 'accepted': 'مقبول', 'rejected': 'مرفوض'}
        lines = [f"📤 تصدير الطلبات - {label} ({len(rows)} طلب)\n{'='*40}"]
        for o in rows:
            lines.append(
                f"\n#{o['id']} | {o['service_name']}\n"
                f"الرقم: {o['target_num']} | محفظة: {o['wallet_num']}\n"
                f"السعر: {o['price']} جنيه | الحالة: {status_map.get(o['status'], o['status'])}\n"
                f"التاريخ: {o['created_at'][:16]}\n"
                f"{'─'*30}"
            )
        export_text = '\n'.join(lines)

        tmp_path = tempfile.mktemp(suffix='.txt')
        with open(tmp_path, 'w', encoding='utf-8') as f:
            f.write(export_text)
        try:
            with open(tmp_path, 'rb') as f:
                bot.send_document(chat_id, f,
                    caption=f"📤 ملف تصدير الطلبات ({label})\nعدد الطلبات: {len(rows)}",
                    visible_file_name=f"orders_{export_type}_{datetime.now().strftime('%Y%m%d')}.txt")
        except Exception as e:
            bot.send_message(chat_id, f"❌ خطأ في التصدير: {e}")
        finally:
            try:
                os.remove(tmp_path)
            except Exception:
                pass
        return

    if data == 'admin_date_filter':
        set_state(user_id, 'admin_date_filter_input')
        today = datetime.now().strftime('%Y-%m-%d')
        bot.send_message(chat_id,
            f"🗓 <b>عرض طلبات تاريخ معين</b>\n\n"
            f"أرسل التاريخ بالصيغة: <code>YYYY-MM-DD</code>\n"
            f"مثال اليوم: <code>{today}</code>",
            parse_mode='HTML')
        return

    if data == 'admin_order_notes':
        set_state(user_id, 'admin_note_order_id_input')
        bot.send_message(chat_id, "📝 أرسل رقم الطلب الذي تريد إضافة ملاحظة عليه:")
        return

    if data.startswith('admin_note_order_'):
        order_id = int(data[17:])
        existing = get_order_notes(order_id)
        existing_txt = f"\n\n📌 الملاحظات الحالية:\n{existing}" if existing else "\n\n📭 لا توجد ملاحظات سابقة."
        set_state(user_id, 'admin_note_order_input', note_order_id=order_id)
        bot.send_message(chat_id, f"📝 اكتب ملاحظتك على الطلب #{order_id}:{existing_txt}")
        return

    if data == 'admin_pending_alert_settings':
        threshold = get_setting('pending_alert_threshold', '10')
        markup = types.InlineKeyboardMarkup()
        for t in ['5', '10', '20', '50']:
            markup.add(types.InlineKeyboardButton(
                f"{'✅ ' if threshold == t else ''}{t} طلب معلق",
                callback_data=f"admin_set_alert_threshold_{t}",
                style='primary', icon_custom_emoji_id=EMOJI_IDS[19]
            ))
        markup.add(types.InlineKeyboardButton("✏️ رقم مخصص", callback_data="admin_pending_alert_custom",
            style='success', icon_custom_emoji_id=EMOJI_IDS[18]))
        markup.add(types.InlineKeyboardButton("🔙 رجوع", callback_data="section_admin",
            style='danger', icon_custom_emoji_id=E_BACK))
        bot.send_message(chat_id,
            f"⚠️ <b>إعداد تنبيه الطلبات المعلقة</b>\n\n"
            f"الحد الحالي: {threshold} طلب معلق\n\n"
            f"اختر الحد الذي عنده يُرسل تنبيه للأدمن:",
            reply_markup=markup, parse_mode='HTML')
        return

    if data.startswith('admin_set_alert_threshold_'):
        threshold = data[26:]
        set_setting('pending_alert_threshold', threshold)
        bot.answer_callback_query(call.id, f"✅ تم ضبط التنبيه على {threshold} طلب", show_alert=True)
        return

    if data == 'admin_pending_alert_custom':
        set_state(user_id, 'admin_pending_alert_threshold_input')
        bot.send_message(chat_id, "✏️ أرسل الرقم الذي تريد التنبيه عنده:")
        return

    if data == 'admin_quick_replies':
        markup = types.InlineKeyboardMarkup()
        for i, reply in enumerate(QUICK_REPLIES):
            preview = reply[:40] + '...' if len(reply) > 40 else reply
            markup.add(types.InlineKeyboardButton(
                f"⚡ {preview}", callback_data=f"admin_qr_pick_{i}",
                style='primary', icon_custom_emoji_id=EMOJI_IDS[20]
            ))
        markup.add(types.InlineKeyboardButton("🔙 رجوع", callback_data="section_admin",
            style='success', icon_custom_emoji_id=E_BACK))
        bot.send_message(chat_id, "⚡ <b>الردود الجاهزة</b>\n\nاختر رداً لإرساله لمستخدم:", reply_markup=markup, parse_mode='HTML')
        return

    if data.startswith('admin_qr_pick_'):
        qr_idx = int(data[14:])
        if qr_idx >= len(QUICK_REPLIES):
            return
        reply_text = QUICK_REPLIES[qr_idx]
        markup = types.InlineKeyboardMarkup()
        markup.add(types.InlineKeyboardButton("📨 إرسال لمستخدم بـ ID", callback_data=f"admin_qr_send_{qr_idx}",
            style='primary', icon_custom_emoji_id=EMOJI_IDS[5]))
        markup.add(types.InlineKeyboardButton("🔙 رجوع", callback_data="admin_quick_replies",
            style='success', icon_custom_emoji_id=E_BACK))
        bot.send_message(chat_id,
            f"⚡ <b>الرد الجاهز:</b>\n\n{reply_text}\n\nاضغط «إرسال» لاختيار المستخدم.",
            reply_markup=markup, parse_mode='HTML')
        return

    if data.startswith('admin_qr_send_'):
        qr_idx = int(data[14:])
        set_state(user_id, 'admin_qr_target_input', qr_index=qr_idx)
        bot.send_message(chat_id, "📨 أرسل ID المستخدم الذي تريد إرسال الرد الجاهز إليه:")
        return

    if data == 'admin_top_users':
        top = get_top_users(10)
        if not top:
            bot.send_message(chat_id, "📭 لا توجد بيانات بعد.")
            return
        lines = ["🏆 <b>أكثر 10 مستخدمين طلباً</b>\n"]
        medals = ['🥇', '🥈', '🥉'] + ['4️⃣', '5️⃣', '6️⃣', '7️⃣', '8️⃣', '9️⃣', '🔟']
        for i, u in enumerate(top):
            medal = medals[i] if i < len(medals) else f"{i+1}."
            lines.append(
                f"{medal} <code>{u['user_id']}</code>\n"
                f"   📦 {u['cnt']} طلب | 💰 {u['total']} جنيه"
            )
        markup = types.InlineKeyboardMarkup()
        markup.add(types.InlineKeyboardButton("🔙 رجوع", callback_data="section_admin",
            style='primary', icon_custom_emoji_id=E_BACK))
        bot.send_message(chat_id, '\n'.join(lines), reply_markup=markup, parse_mode='HTML')
        return

    if data == 'admin_section_stats':
        stats = get_section_stats()
        month_stats = get_section_income_summary()
        if not stats and not month_stats:
            bot.send_message(chat_id, "📭 لا توجد بيانات بعد.")
            return
        lines = ["📊 <b>إحصائيات الأقسام</b>\n"]
        lines.append("━━━━ إجمالي كل الوقت ━━━━")
        for s in stats:
            lines.append(f"📂 <b>{s['section_name']}</b>: {s['cnt']} طلب | 💰 {s['total']} جنيه")
        lines.append(f"\n━━━━ الشهر الحالي ({datetime.now().strftime('%Y-%m')}) ━━━━")
        for s in month_stats:
            lines.append(f"📂 <b>{s['section_name']}</b>: {s['cnt']} طلب | 💰 {s['total']} جنيه")
        markup = types.InlineKeyboardMarkup()
        markup.add(types.InlineKeyboardButton("🔙 رجوع", callback_data="section_admin",
            style='primary', icon_custom_emoji_id=E_BACK))
        bot.send_message(chat_id, '\n'.join(lines), reply_markup=markup, parse_mode='HTML')
        return

    if data == 'admin_recent_users':
        users = get_recent_users(10)
        if not users:
            bot.send_message(chat_id, "📭 لا يوجد مستخدمون بعد.")
            return
        lines = ["🆕 <b>أحدث 10 مستخدمين</b>\n"]
        for u in users:
            uname = f"@{u['username']}" if u['username'] else 'بدون يوزر'
            lines.append(
                f"👤 <code>{u['user_id']}</code> | {u['first_name'] or '—'} | {uname}\n"
                f"   📅 {str(u['joined_at'])[:16]}"
            )
        markup = types.InlineKeyboardMarkup()
        markup.add(types.InlineKeyboardButton("🔙 رجوع", callback_data="section_admin",
            style='primary', icon_custom_emoji_id=E_BACK))
        bot.send_message(chat_id, '\n'.join(lines), reply_markup=markup, parse_mode='HTML')
        return

    if data == 'admin_search_username':
        set_state(user_id, 'admin_search_username_input')
        bot.send_message(chat_id,
            "🔎 <b>بحث عن مستخدم بالاسم</b>\n\n"
            "أرسل اسم المستخدم (يوزر أو اسم عرض):\n"
            "مثال: <code>ahmed</code> أو <code>@ahmed123</code>",
            parse_mode='HTML')
        return

    if data == 'admin_announcement':
        ann = get_announcement()
        ann_display = ann if ann else '❌ لا يوجد إعلان مثبت حالياً.'
        markup = types.InlineKeyboardMarkup()
        markup.add(types.InlineKeyboardButton("✏️ تعيين / تغيير الإعلان", callback_data="admin_announcement_set",
            style='danger', icon_custom_emoji_id=EMOJI_IDS[18]))
        if ann:
            markup.add(types.InlineKeyboardButton("🗑 حذف الإعلان", callback_data="admin_announcement_clear",
                style='danger', icon_custom_emoji_id=EMOJI_IDS[9]))
        markup.add(types.InlineKeyboardButton("🔙 رجوع", callback_data="section_admin",
            style='success', icon_custom_emoji_id=E_BACK))
        bot.send_message(chat_id,
            f"📣 <b>الإعلان المثبت</b>\n\n"
            f"الإعلان الحالي:\n{ann_display}\n\n"
            f"ℹ️ يظهر هذا الإعلان لكل مستخدم عند بدء البوت.",
            reply_markup=markup, parse_mode='HTML')
        return

    if data == 'admin_announcement_set':
        set_state(user_id, 'admin_announcement_input')
        bot.send_message(chat_id, "📣 أرسل نص الإعلان الجديد:")
        return

    if data == 'admin_announcement_clear':
        clear_announcement()
        bot.send_message(chat_id, "✅ تم حذف الإعلان المثبت.")
        return

    if data == 'admin_daily_limit':
        current = get_daily_order_limit()
        limit_display = f"{current} طلب/يوم" if current > 0 else "غير محدود"
        markup = types.InlineKeyboardMarkup()
        for lv in ['1', '2', '3', '5', '10']:
            label = f"{'✅ ' if str(current) == lv else ''}{lv} طلبات/يوم"
            markup.add(types.InlineKeyboardButton(label, callback_data=f"admin_set_daily_limit_{lv}",
                style='primary', icon_custom_emoji_id=EMOJI_IDS[19]))
        markup.add(types.InlineKeyboardButton(
            f"{'✅ ' if current == 0 else ''}♾ بلا حد", callback_data="admin_set_daily_limit_0",
            style='success', icon_custom_emoji_id=EMOJI_IDS[0]))
        markup.add(types.InlineKeyboardButton("✏️ رقم مخصص", callback_data="admin_daily_limit_custom",
            style='primary', icon_custom_emoji_id=EMOJI_IDS[18]))
        markup.add(types.InlineKeyboardButton("🔙 رجوع", callback_data="section_admin",
            style='danger', icon_custom_emoji_id=E_BACK))
        bot.send_message(chat_id,
            f"🚦 <b>حد الطلبات اليومي</b>\n\n"
            f"الحد الحالي: <b>{limit_display}</b>\n\n"
            f"اختر الحد المناسب لكل مستخدم يومياً:",
            reply_markup=markup, parse_mode='HTML')
        return

    if data.startswith('admin_set_daily_limit_'):
        val = int(data[22:])
        set_setting('daily_order_limit', str(val))
        label = f"{val} طلبات/يوم" if val > 0 else "بلا حد"
        bot.answer_callback_query(call.id, f"✅ تم الضبط على {label}", show_alert=True)
        return

    if data == 'admin_daily_limit_custom':
        set_state(user_id, 'admin_daily_limit_input')
        bot.send_message(chat_id, "✏️ أرسل الحد اليومي للطلبات (0 = بلا حد):")
        return

    if data == 'admin_db_backup':
        tmp_path = tempfile.mktemp(suffix='.db')
        try:
            shutil.copy2(DATABASE_PATH, tmp_path)
            now_str = datetime.now().strftime('%Y%m%d_%H%M%S')
            with open(tmp_path, 'rb') as f:
                bot.send_document(chat_id, f,
                    caption=f"💾 نسخة احتياطية من قاعدة البيانات\n📅 {datetime.now().strftime('%Y-%m-%d %H:%M')}",
                    visible_file_name=f"backup_{now_str}.db")
        except Exception as e:
            bot.send_message(chat_id, f"❌ خطأ في إنشاء النسخة الاحتياطية: {e}")
        finally:
            try:
                os.remove(tmp_path)
            except Exception:
                pass
        return

    if data == 'admin_delete_order':
        set_state(user_id, 'admin_delete_order_input')
        bot.send_message(chat_id,
            "🗑 <b>حذف طلب</b>\n\n"
            "⚠️ تنبيه: الحذف نهائي ولا يمكن التراجع!\n\n"
            "أرسل رقم الطلب الذي تريد حذفه:",
            parse_mode='HTML')
        return

    if data.startswith('admin_confirm_delete_'):
        oid = int(data[21:])
        conn = get_db_connection()
        row = conn.execute('SELECT * FROM orders WHERE id=?', (oid,)).fetchone()
        conn.close()
        if not row:
            bot.send_message(chat_id, "❌ الطلب غير موجود.")
            return
        delete_order_by_id(oid)
        bot.send_message(chat_id, f"✅ تم حذف الطلب #{oid} نهائياً.")
        return

    if data.startswith('admin_sec_admin_manage_'):
        section = data[22:]
        sections = {
            'vodafone': 'فودافون', 'we': 'وي', 'natera': 'النترا',
            'orange': 'أورنج', 'etisalat': 'اتصالات', 'tamween': 'تموين'
        }
        sname = sections.get(section, section)
        conn = get_db_connection()
        sec_admins = conn.execute('SELECT * FROM section_admins WHERE section=?', (section,)).fetchall()
        conn.close()
        markup = types.InlineKeyboardMarkup()
        for sa in sec_admins:
            markup.add(
                types.InlineKeyboardButton(f"👤 {sa['user_id']}", callback_data="noop"),
                types.InlineKeyboardButton("🗑 إزالة", callback_data=f"admin_rem_sec_admin_{sa['id']}",
                    style='danger', icon_custom_emoji_id=EMOJI_IDS[9])
            )
        markup.add(types.InlineKeyboardButton(
            "➕ إضافة ادمن لهذا القسم",
            callback_data=f"admin_add_sec_admin_{section}",
            style='success', icon_custom_emoji_id=EMOJI_IDS[7]))
        markup.add(types.InlineKeyboardButton("🔙 رجوع", callback_data="admin_section_admin",
            style='danger', icon_custom_emoji_id=E_BACK))
        text_out = f"🗂 مشرفو قسم {sname}:\n\nعدد المشرفين: {len(sec_admins)}"
        bot.send_message(chat_id, text_out, reply_markup=markup)
        return

if __name__ == '__main__':
    print("🚀 جاري تشغيل البوت...")
    init_database()
    print("✅ قاعدة البيانات جاهزة")
    print("✅ البوت يعمل الآن!")
    bot.polling(none_stop=True, interval=0, timeout=20)