
import os
import asyncio
import sqlite3

from aiogram import Bot, Dispatcher
from aiogram.filters import CommandStart
from aiogram.types import (
    Message,
    InlineKeyboardMarkup,
    InlineKeyboardButton,
    WebAppInfo,
    MenuButtonWebApp
)

TOKEN = os.getenv("BOT_TOKEN")
if not TOKEN:
    raise RuntimeError("Set BOT_TOKEN in Railway Variables")

WEBAPP_URL = "https://zupixupbot-production.up.railway.app"

db = sqlite3.connect("zupixup.db")
db.execute("""
CREATE TABLE IF NOT EXISTS users (
    user_id INTEGER PRIMARY KEY,
    username TEXT,
    coins INTEGER DEFAULT 100
)
""")
db.commit()

bot = Bot(TOKEN)
dp = Dispatcher()


@dp.message(CommandStart())
async def start(message: Message):
    db.execute(
        "INSERT OR IGNORE INTO users(user_id, username) VALUES (?, ?)",
        (message.from_user.id, message.from_user.username or "")
    )
    db.commit()

    keyboard = InlineKeyboardMarkup(
        inline_keyboard=[
            [
                InlineKeyboardButton(
                    text="💜 Открыть ZupixUp",
                    web_app=WebAppInfo(url=WEBAPP_URL)
                )
            ]
        ]
    )

    await message.answer(
        "💜 Добро пожаловать в ZupixUp!\n\n"
        "Открой наше приложение и собирай подарки!",
        reply_markup=keyboard
    )


async def main():
    await bot.set_chat_menu_button(
        menu_button=MenuButtonWebApp(
            text="ZupixUp",
            web_app=WebAppInfo(url=WEBAPP_URL)
        )
    )
    await dp.start_polling(bot)


if __name__ == "__main__":
    asyncio.run(main())
