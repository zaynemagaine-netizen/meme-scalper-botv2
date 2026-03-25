import aiosqlite
import time


DB_NAME = "bot.db"


async def add_vip(user_id: int, days: int):

    expire = int(time.time()) + days * 86400

    async with aiosqlite.connect(DB_NAME) as db:
        await db.execute(
            "INSERT INTO vip (user_id, expire) VALUES (?, ?)",
            (user_id, expire)
        )
        await db.commit()


async def is_vip(user_id: int):

    now = int(time.time())

    async with aiosqlite.connect(DB_NAME) as db:
        cursor = await db.execute(
            "SELECT expire FROM vip WHERE user_id=?",
            (user_id,)
        )

        row = await cursor.fetchone()

        if row is None:
            return False

        expire = row[0]

        return expire > now
