from aiogram import Router, F, types, Bot
from aiogram.filters import Command
from aiogram.types import Message, CallbackQuery, FSInputFile
from aiogram.fsm.context import FSMContext
from aiogram.fsm.state import State, StatesGroup
import kb
import database as db
import config
import os

router = Router()

class AdminStates(StatesGroup):
    waiting_for_broadcast = State()
    waiting_for_video_note = State()
    waiting_for_photo = State()
    waiting_for_link_text = State()
    waiting_for_link_url = State()

def is_admin(user_id):
    return user_id in config.ADMIN_IDS

@router.message(Command("admin"))
async def admin_panel(message: Message):
    if not is_admin(message.from_user.id):
        return
    await message.answer("Добро пожаловать в админ-панель!", reply_markup=kb.get_admin_kb())

@router.callback_query(F.data == "admin_main")
async def admin_main(callback: CallbackQuery):
    if not is_admin(callback.from_user.id): return
    await callback.message.edit_text("Добро пожаловать в админ-панель!", reply_markup=kb.get_admin_kb())

@router.callback_query(F.data == "admin_stats")
async def admin_stats(callback: CallbackQuery):
    if not is_admin(callback.from_user.id): return
    count = await db.get_stats()
    await callback.answer(f"Всего пользователей: {count}", show_alert=True)

@router.callback_query(F.data == "admin_export")
async def admin_export(callback: CallbackQuery):
    if not is_admin(callback.from_user.id): return
    if os.path.exists(db.DB_PATH):
        await callback.message.answer_document(FSInputFile(db.DB_PATH), caption="Выгрузка базы данных")
    else:
        await callback.answer("Файл БД не найден", show_alert=True)

@router.callback_query(F.data == "admin_broadcast")
async def admin_broadcast(callback: CallbackQuery, state: FSMContext):
    if not is_admin(callback.from_user.id): return
    await callback.message.answer("Введите сообщение для рассылки (текст, фото или видео):")
    await state.set_state(AdminStates.waiting_for_broadcast)

@router.message(AdminStates.waiting_for_broadcast)
async def process_broadcast(message: Message, state: FSMContext, bot: Bot):
    users = await db.get_all_users()
    count = 0
    await message.answer(f"Начинаю рассылку на {len(users)} пользователей...")
    
    for user_id in users:
        try:
            await bot.copy_message(chat_id=user_id, from_chat_id=message.chat.id, message_id=message.message_id)
            count += 1
        except Exception:
            pass
            
    await message.answer(f"Рассылка завершена! Получили: {count}")
    await state.clear()

@router.callback_query(F.data == "admin_settings")
async def admin_settings(callback: CallbackQuery):
    if not is_admin(callback.from_user.id): return
    await callback.message.edit_text("Настройки бота:", reply_markup=kb.get_settings_kb())

@router.callback_query(F.data == "set_video_note")
async def set_video_note(callback: CallbackQuery, state: FSMContext):
    if not is_admin(callback.from_user.id): return
    await callback.message.answer("Отправьте кружок (video note), который будет выводиться пользователям:")
    await state.set_state(AdminStates.waiting_for_video_note)

@router.message(AdminStates.waiting_for_video_note, F.video_note)
async def process_video_note(message: Message, state: FSMContext):
    await db.set_setting("video_note_id", message.video_note.file_id)
    await message.answer("Кружок успешно обновлен!")
    await state.clear()

@router.callback_query(F.data == "set_photo")
async def set_photo(callback: CallbackQuery, state: FSMContext):
    if not is_admin(callback.from_user.id): return
    await callback.message.answer("Отправьте фото для первого сообщения:")
    await state.set_state(AdminStates.waiting_for_photo)

@router.message(AdminStates.waiting_for_photo, F.photo)
async def process_photo(message: Message, state: FSMContext):
    await db.set_setting("photo_url", message.photo[-1].file_id)
    await message.answer("Фото обновлено!")
    await state.clear()

@router.callback_query(F.data == "set_link_text")
async def set_link_text(callback: CallbackQuery, state: FSMContext):
    if not is_admin(callback.from_user.id): return
    await callback.message.answer("Введите текст для финальной кнопки:")
    await state.set_state(AdminStates.waiting_for_link_text)

@router.message(AdminStates.waiting_for_link_text)
async def process_link_text(message: Message, state: FSMContext):
    await db.set_setting("link_text", message.text)
    await message.answer("Текст кнопки обновлен!")
    await state.clear()

@router.callback_query(F.data == "set_link_url")
async def set_link_url(callback: CallbackQuery, state: FSMContext):
    if not is_admin(callback.from_user.id): return
    await callback.message.answer("Введите URL для финальной кнопки (например, https://t.me/...):")
    await state.set_state(AdminStates.waiting_for_link_url)

@router.message(AdminStates.waiting_for_link_url)
async def process_link_url(message: Message, state: FSMContext):
    if not message.text.startswith("http"):
        await message.answer("Ошибка! Ссылка должна начинаться с http или https")
        return
    await db.set_setting("link_url", message.text)
    await message.answer("Ссылка обновлена!")
    await state.clear()
