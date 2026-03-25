import random
import time


names = [
    "DOGEAI",
    "PEPEX",
    "MOONKING",
    "SOLINU",
    "ROCKET",
    "BANANA",
    "FLOKI2",
    "MEMEX",
    "SHIBA2",
    "GIGA"
]


def make_call():

    token = random.choice(names)

    mc = random.randint(20000, 200000)
    liq = random.randint(5000, 50000)
    holders = random.randint(20, 400)
    score = random.randint(60, 98)

    data = {
        "token": token,
        "mc": mc,
        "liq": liq,
        "holders": holders,
        "score": score,
        "time": int(time.time())
    }

    return data


def format_call(data):

    text = (
        "🚀 NEW CALL\n\n"
        f"Token: {data['token']}\n"
        f"MC: ${data['mc']}\n"
        f"Liquidity: ${data['liq']}\n"
        f"Holders: {data['holders']}\n"
        f"Score: {data['score']}\n\n"
        "⚠ DYOR"
    )

    return text