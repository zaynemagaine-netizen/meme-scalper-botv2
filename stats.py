from db.database import db


# ---------------- ADD CALL ----------------

async def add_call():

    await db.execute(
        """
        INSERT INTO stats
        (calls, wins, losses, x2, x5, x10, best)
        VALUES (1,0,0,0,0,0,0)
        """
    )

    await db.commit()


# ---------------- ADD WIN ----------------

async def add_win(mult):

    await db.execute(
        "UPDATE stats SET wins = wins + 1"
    )

    if mult >= 2:

        await db.execute(
            "UPDATE stats SET x2 = x2 + 1"
        )

    if mult >= 5:

        await db.execute(
            "UPDATE stats SET x5 = x5 + 1"
        )

    if mult >= 10:

        await db.execute(
            "UPDATE stats SET x10 = x10 + 1"
        )

    # update best

    cur = await db.execute(
        "SELECT MAX(best) FROM stats"
    )

    row = await cur.fetchone()

    best = row[0] or 0

    if mult > best:

        await db.execute(
            "UPDATE stats SET best = ?",
            (mult,)
        )

    await db.commit()


# ---------------- ADD LOSS ----------------

async def add_loss():

    await db.execute(
        "UPDATE stats SET losses = losses + 1"
    )

    await db.commit()


# ---------------- GET STATS ----------------

async def get_stats():

    cur = await db.execute(
        """
        SELECT
        SUM(calls),
        SUM(wins),
        SUM(losses),
        SUM(x2),
        SUM(x5),
        SUM(x10),
        MAX(best)
        FROM stats
        """
    )

    row = await cur.fetchone()

    if not row:

        return 0,0,0,0,0,0,0

    calls = row[0] or 0
    wins = row[1] or 0
    losses = row[2] or 0
    x2 = row[3] or 0
    x5 = row[4] or 0
    x10 = row[5] or 0
    best = row[6] or 0

    return calls, wins, losses, x2, x5, x10, best