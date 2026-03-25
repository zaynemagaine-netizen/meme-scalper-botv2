import requests


RUG_URL = "https://api.rugcheck.xyz/v1/tokens/"


async def check_rug(token):

    try:

        url = RUG_URL + token

        r = requests.get(url, timeout=10)

        data = r.json()

        risk = data.get("score", 0)

        lp = data.get("liquidityLocked", False)

        mint = data.get("mintDisabled", False)

        freeze = data.get("freezeDisabled", False)

        if risk >= 80:
            status = "SAFE"

        elif risk >= 50:
            status = "RISK"

        else:
            status = "DANGER"

        return {
            "score": risk,
            "lp": lp,
            "mint": mint,
            "freeze": freeze,
            "status": status
        }

    except Exception as e:

        print("RUG ERROR", e)

        return {
            "score": 0,
            "lp": False,
            "mint": False,
            "freeze": False,
            "status": "UNKNOWN"
        }