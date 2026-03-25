import aiosqlite

db = None


async def init_db():

    global db

    db = await aiosqlite.connect("bot.db")

    # ---------------- USERS ----------------

    await db.execute(
        """
        CREATE TABLE IF NOT EXISTS users(
            id INTEGER PRIMARY KEY,
            wallet TEXT,
            vip INTEGER DEFAULT 0,
            vip_until INTEGER DEFAULT 0
        )
        """
    )

    # ---------------- STATS ----------------

    await db.execute(
        """
        CREATE TABLE IF NOT EXISTS stats(
            calls INTEGER,
            wins INTEGER,
            losses INTEGER,
            x2 INTEGER,
            x5 INTEGER,
            x10 INTEGER,
            best INTEGER
        )
        """
    )

    # ---------------- HISTORY ----------------

    await db.execute(
        """
        CREATE TABLE IF NOT EXISTS history(
            token TEXT,
            mc INTEGER,
            liq INTEGER,
            time INTEGER
        )
        """
    )

    # ---------------- CALL TRACKING ----------------

    await db.execute(
        """
        CREATE TABLE IF NOT EXISTS calls(
            token TEXT,
            start_mc INTEGER,
            last_mc INTEGER,
            status TEXT
        )
        """
    )

    # ---------------- PAYMENTS ----------------

    await db.execute(
        """
        CREATE TABLE IF NOT EXISTS payments(
            user INTEGER,
            amount REAL,
            tx TEXT,
            time INTEGER
        )
        """
    )

    # ---------------- ADMIN LOG ----------------

    await db.execute(
        """
        CREATE TABLE IF NOT EXISTS admin(
            action TEXT,
            time INTEGER
        )
        """
    )

    await db.commit()