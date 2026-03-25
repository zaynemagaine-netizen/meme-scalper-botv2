import aiosqlite

from config.config import ADMIN_ID

DB_NAME = "bot.db"


def is_admin(user_id: int):

    return user_id == ADMIN_ID


async def get_users():

    async with aiosqlite.connect(DB_NAME) as db:

        cursor = await db.execute(
            "SELECT user_id FROM users"
        )

        rows = await cursor.fetchall()

        return [r[0] for r in rows]


async def give_vip(user_id: int):

    async with aiosqlite.connect(DB_NAME) as db:

        await db.execute(
            "INSERT INTO vip (user_id, expire) VALUES (?, 9999999999)",
            (user_id,)
        )

        await db.commit()