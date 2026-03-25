import random


def liq_status():

    r = random.randint(1, 100)

    if r < 20:
        return "Unlocked"

    if r < 50:
        return "Partial"

    if r < 80:
        return "Locked"

    return "Locked + Burned"