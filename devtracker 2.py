import random


async def check_dev(token):

    # later connect real api

    rugs = random.randint(0, 5)

    age = random.randint(0, 100)

    if rugs == 0 and age > 50:

        status = "SAFE"

    elif rugs <= 2:

        status = "UNKNOWN"

    else:

        status = "RISK"

    return {
        "rugs": rugs,
        "age": age,
        "status": status
    }