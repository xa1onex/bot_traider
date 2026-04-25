from aiogram.types import InlineKeyboardMarkup, InlineKeyboardButton
from aiogram.utils.keyboard import InlineKeyboardBuilder

def get_start_kb():
    builder = InlineKeyboardBuilder()
    builder.add(InlineKeyboardButton(text="Расскажи про свои проекты?", callback_data="about_projects"))
    return builder.as_markup()

def get_projects_kb():
    builder = InlineKeyboardBuilder()
    builder.add(InlineKeyboardButton(text="Я смогу начать с полного 0?", callback_data="can_i_start"))
    return builder.as_markup()

async def get_final_kb(link_text, link_url):
    builder = InlineKeyboardBuilder()
    builder.add(InlineKeyboardButton(text=link_text, url=link_url))
    return builder.as_markup()

def get_admin_kb():
    builder = InlineKeyboardBuilder()
    builder.row(InlineKeyboardButton(text="📊 Статистика", callback_data="admin_stats"))
    builder.row(InlineKeyboardButton(text="📢 Рассылка", callback_data="admin_broadcast"))
    builder.row(InlineKeyboardButton(text="💾 Выгрузка БД", callback_data="admin_export"))
    builder.row(InlineKeyboardButton(text="⚙️ Настройки", callback_data="admin_settings"))
    return builder.as_markup()

def get_settings_kb():
    builder = InlineKeyboardBuilder()
    builder.row(InlineKeyboardButton(text="📹 Сменить кружок", callback_data="set_video_note"))
    builder.row(InlineKeyboardButton(text="🖼 Сменить фото (Старт)", callback_data="set_photo"))
    builder.row(InlineKeyboardButton(text="🔗 Сменить текст кнопки", callback_data="set_link_text"))
    builder.row(InlineKeyboardButton(text="🌐 Сменить ссылку кнопки", callback_data="set_link_url"))
    builder.row(InlineKeyboardButton(text="⬅️ Назад", callback_data="admin_main"))
    return builder.as_markup()
