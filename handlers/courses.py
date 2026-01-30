from aiogram import types
from loader import dp, db
from aiogram.types import ReplyKeyboardMarkup, KeyboardButton


@dp.message_handler(text="📚 Courses")
async def courses_handler(message: types.Message):
    rows = await db.fetch("SELECT name FROM courses")

    keyboard = ReplyKeyboardMarkup(resize_keyboard=True)
    for row in rows:
        keyboard.add(KeyboardButton(text=row['name']))

    await message.answer("📚 Mavjud kurslar:", reply_markup=keyboard)


@dp.message_handler()
async def course_info(message: types.Message):
    course = await db.fetchrow(
        "SELECT description FROM courses WHERE name=$1",
        message.text
    )

    if course:
        await message.answer(
            f"📘 *Kurs haqida*\n\n{course['description']}",
            parse_mode="Markdown"
        )
