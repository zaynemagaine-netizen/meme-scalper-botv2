import random


def dev_status():

    r = random.randint(1, 100)

    if r < 20:
        return "Bad"

    if r < 40:
        return "New"

    if r < 70:
        return "Clean"

    return "Trusted"