from aiogram import Router, types
from aiogram.filters import CommandStart

import aiosqlite

router = Router()


@router.message(CommandStart())
async def start_cmd(message: types.Message):

    user_id = message.from_user.id
    username = message.from_user.username

    # save user
    async with aiosqlite.connect("bot.db") as db:
        await db.execute(
            "INSERT OR IGNORE INTO users (user_id, username) VALUES (?, ?)",
            (user_id, username)
        )
        await db.commit()

    text = (
        "🚀 <b>Welcome to Meme Scalper</b>\n\n"
        "Best meme coin scanner & trading bot\n\n"
        "Use /menu to open panel"
    )

    await message.answer(text)


def register_start(dp):
    dp.include_router(router)