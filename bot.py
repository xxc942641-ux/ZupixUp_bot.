import os
import asyncio
import sqlite3
from aiogram import Bot, Dispatcher
from aiogram.filters import CommandStart
from aiogram.types import Message, ReplyKeyboardMarkup, KeyboardButton

TOKEN = os.getenv("BOT_TOKEN")
if not TOKEN:
    raise RuntimeError("Set BOT_TOKEN in Railway Variables")

db = sqlite3.connect("zupixup.db")
db.execute("""CREATE TABLE IF NOT EXISTS users (
    user_id INTEGER PRIMARY KEY,
    username TEXT,
    coins INTEGER DEFAULT 100
)""")
db.commit()

menu = ReplyKeyboardMarkup(
    keyboard=[
        [KeyboardButton(text="👤 Профиль"), KeyboardButton(text="🎁 Инвентарь")],
        [KeyboardButton(text="🎯 Задания"), KeyboardButton(text="🎁 Кейсы")],
        [KeyboardButton(text="⬆️ Апгрейд")]
    ],
    resize_keyboard=True
)

bot = Bot(TOKEN)
dp = Dispatcher()

@dp.message(CommandStart())
async def start(message: Message):
    db.execute(
        "INSERT OR IGNORE INTO users(user_id, username) VALUES (?, ?)",
        (message.from_user.id, message.from_user.username or "")
    )
    db.commit()
    await message.answer(
        "✨ Добро пожаловать в ZupixUp!\nЭто стартовая версия бота.",
        reply_markup=menu
    )

@dp.message(lambda m: m.text == "👤 Профиль")
async def profile(message: Message):
    row = db.execute(
        "SELECT coins FROM users WHERE user_id=?",
        (message.from_user.id,)
    ).fetchone()
    coins = row[0] if row else 0
    await message.answer(f"👤 Твой профиль\nБаланс: {coins} ⭐")

@dp.message(lambda m: m.text == "🎁 Инвентарь")
async def inventory(message: Message):
    await message.answer("🎁 Инвентарь пока пуст. Здесь будут отображаться полученные подарки.")

@dp.message(lambda m: m.text == "🎯 Задания")
async def tasks(message: Message):
    await message.answer("🎯 Задания\nСкоро здесь появятся ежедневные задания.")

@dp.message(lambda m: m.text == "🎁 Кейсы")
async def cases(message: Message):
    await message.answer("🎁 Раздел кейсов\nВ этой безопасной демо-версии нет платных случайных розыгрышей.")

@dp.message(lambda m: m.text == "⬆️ Апгрейд")
async def upgrade(message: Message):
    await message.answer("⬆️ Апгрейд\nЗдесь будет косметическое улучшение предметов без ставок и денежных призов.")

async def main():
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())
