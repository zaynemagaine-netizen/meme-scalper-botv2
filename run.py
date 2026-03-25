import asyncio
import logging

from aiogram import Bot, Dispatcher

from config.config import BOT_TOKEN

from bot.handlers import router
from db.database import init_db

from tasks.auto_calls import auto_calls
from tasks.result_tracker import result_tracker


logging.basicConfig(level=logging.INFO)


async def main():

    print("BOT START")

    await init_db()

    bot = Bot(token=BOT_TOKEN)

    dp = Dispatcher()

    dp.include_router(router)

    asyncio.create_task(
        auto_calls(bot)
    )

    asyncio.create_task(
        result_tracker()
    )

    await dp.start_polling(bot)


if __name__ == "__main__":
    asyncio.run(main())