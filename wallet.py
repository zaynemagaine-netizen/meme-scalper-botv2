import aiosqlite

DB_NAME = "bot.db"


async def save_wallet(user_id: int, wallet: str):

    async with aiosqlite.connect(DB_NAME) as db:

        await db.execute(
            "DELETE FROM wallets WHERE user_id=?",
            (user_id,)
        )

        await db.execute(
            "INSERT INTO wallets (user_id, wallet) VALUES (?, ?)",
            (user_id, wallet)
        )

        await db.commit()


async def get_wallet(user_id: int):

    async with aiosqlite.connect(DB_NAME) as db:

        cursor = await db.execute(
            "SELECT wallet FROM wallets WHERE user_id=?",
            (user_id,)
        )

        row = await cursor.fetchone()

        if row:
            return row[0]

        return None