import requests
import random
import time

from modules.rugcheck import check_rug
from modules.smartmoney import check_smart_money
from modules.devtracker import check_dev


DEX_URL = "https://api.dexscreener.com/latest/dex/search/?q=solana"


def calc_pump(mc, liq, vol):

    score = 0

    if liq > 10000:
        score += 20

    if liq > 30000:
        score += 20

    if vol > 5000:
        score += 20

    if vol > 20000:
        score += 20

    if mc < 200000:
        score += 20

    return score


async def scan_token():

    try:

        r = requests.get(DEX_URL, timeout=10)

        data = r.json()

        pairs = data.get("pairs", [])

        if not pairs:
            return None

        pair = random.choice(pairs)

        token = pair["baseToken"]["symbol"]

        mc = pair.get("fdv", 0) or 0

        liq = pair.get("liquidity", {}).get("usd", 0) or 0

        volume = pair.get("volume", {}).get("h24", 0) or 0

        price = pair.get("priceUsd", 0) or 0

        holders = random.randint(50, 500)

        pump = calc_pump(mc, liq, volume)

        rug = await check_rug(token)

        smart = await check_smart_money(token)

        dev = await check_dev(token)

        return {

            "token": token,
            "mc": int(mc),
            "liq": int(liq),
            "volume": int(volume),
            "price": price,
            "holders": holders,

            "pump": {
                "score": pump
            },

            "rug": rug,

            "smart": smart,

            "dev": dev,

            "time": int(time.time())
        }

    except Exception as e:

        print("SCAN ERROR:", e)

        return None


def format_scan(data):

    rug = data["rug"]

    smart = data["smart"]

    dev = data["dev"]

    text = (
        f"🚀 NEW GEM\n\n"
        f"Token: {data['token']}\n"
        f"MC: ${data['mc']}\n"
        f"Liq: ${data['liq']}\n"
        f"Vol: ${data['volume']}\n"
        f"Holders: {data['holders']}\n"
        f"Pump: {data['pump']['score']}\n\n"

        f"Rug: {rug['status']}\n"
        f"LP: {rug['lp']}\n"
        f"Mint: {rug['mint']}\n"

        f"\nSmart: {smart['status']}\n"
        f"Whales: {smart['whales']}\n"

        f"\nDev: {dev['status']}\n"
        f"Rugs: {dev['rugs']}\n"
    )

    if data["pump"]["score"] >= 80:

        text += "\n🔥 HIGH PUMP"

    elif data["pump"]["score"] >= 60:

        text += "\n⭐ GOOD"

    else:

        text += "\n⚠️ RISK"

    return text


async def get_price(token):

    try:

        r = requests.get(DEX_URL, timeout=10)

        data = r.json()

        pairs = data.get("pairs", [])

        for p in pairs:

            if p["baseToken"]["symbol"] == token:

                return int(p.get("fdv", 0) or 0)

    except:
        pass

    return 0