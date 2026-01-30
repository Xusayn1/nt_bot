from aiogram import types
from loader import dp, db


@dp.message_handler(text="📞 Contacts")
async def contacts_handler(message: types.Message):
    rows = await db.fetch("SELECT name, phone FROM branches")

    text = "📞 *Najot Ta’lim filiallari*\n\n"
    for row in rows:
        text += f"📍 {row['name']}\n☎️ {row['phone']}\n\n"

    await message.answer(text, parse_mode="Markdown")
