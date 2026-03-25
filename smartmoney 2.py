import random


async def check_smart_money(token):

    # later connect helius / birdeye

    whales = random.randint(0, 5)

    buys = random.randint(0, 20)

    if whales >= 3:
        status = "STRONG"

    elif whales >= 1:
        status = "BUYING"

    else:
        status = "NONE"

    return {
        "whales": whales,
        "buys": buys,
        "status": status
    }