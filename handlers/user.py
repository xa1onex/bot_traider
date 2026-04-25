from aiogram import Router, F, types
from aiogram.filters import CommandStart
from aiogram.types import Message, CallbackQuery, FSInputFile
import kb
import database as db

router = Router()

@router.message(CommandStart())
async def cmd_start(message: Message):
    await db.add_user(message.from_user.id, message.from_user.username, message.from_user.full_name)
    
    text1 = (
        "Привет 👋 Меня зовут Миша, мне 22 года.\n\n"
        "Свой путь я начал в 18 лет и уже более 4 лет торгую на финансовых рынках.\n\n"
        "За это время я успел приобрести много ценного опыта и добиться высокого финансового результата в столь небольшом возрасте💸\n\n"
        "Сразу скажу - я ничего не продаю! Всякие курсы и так далее - точно мимо.\n\n"
        "Возникает вопрос: Зачем я снимаю видео на ютуб?\n\n"
        "То что я снимаю видео на Ютуб - мой способ прокачивать медийность и знакомиться с такими же людьми, кто хочет зарабатывать не руками, а головой, сидя дома 💪"
    )
    
    await message.answer(text1)
    
    text2 = (
        "Кстати, о моем комьюнити 👇\n"
        "Нас уже более 800 человек — трейдеров, кто идёт к стабильному профиту вместе 💪\n\n"
        "Периодически мы собираемся в Москве, проводим встречи, общаемся, делимся опытом и просто круто проводим время 🔥"
    )
    
    photo_id = await db.get_setting("photo_url")
    if photo_id:
        try:
            await message.answer_photo(photo_id, caption=text2, reply_markup=kb.get_start_kb())
        except Exception:
            await message.answer(text2, reply_markup=kb.get_start_kb())
    else:
        # If no photo is set by admin, just send text
        await message.answer(text2, reply_markup=kb.get_start_kb())

@router.callback_query(F.data == "about_projects")
async def about_projects(callback: CallbackQuery):
    await callback.message.delete()
    
    text = (
        "🔸 VIP-канал — там я делюсь своими сделками и сигналами в реальном времени.\n"
        "🔸 Академия трейдинга — это группа чатов по разным направлениям: от стратегий торговли до психологии трейдинга.\n\n"
        "Я постарался объяснить материал так, как хотел бы, чтобы объяснили мне, когда я только начинал свой путь\n\n"
        "Это база, на которой ты построишь свою карьеру в трейдинге 📈"
    )
    
    await callback.message.answer(text, reply_markup=kb.get_projects_kb())
    
    video_note_id = await db.get_setting("video_note_id")
    if video_note_id:
        try:
            await callback.message.answer_video_note(video_note_id)
        except Exception as e:
            print(f"Error sending video note: {e}")

@router.callback_query(F.data == "can_i_start")
async def can_i_start(callback: CallbackQuery):
    await callback.message.delete()
    
    text = (
        "⚠️Частая ошибка новичков — думать, что для трейдинга нужно профильное образование или большой капитал -\n"
        "на деле всё не так\n\n"
        "Начать можно с полного нуля — не важно, кем ты работал раньше.\n\n"
        "Тебе не нужны миллионы на счету чтобы понять: твоё это или нет\n\n"
        "Достаточно иметь 50–100$ и желание разобраться 📈\n\n"
        "Если заинтересовал, жми кнопку ниже, буду рад видеть тебя в моем сообществе👇"
    )
    
    link_text = await db.get_setting("link_text")
    link_url = await db.get_setting("link_url")
    
    await callback.message.answer(text, reply_markup=await kb.get_final_kb(link_text, link_url))
