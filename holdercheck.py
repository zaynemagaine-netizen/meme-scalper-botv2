import random


def holder_stats():

    holders = random.randint(20, 500)

    top10 = random.randint(5, 40)

    return {
        "holders": holders,
        "top10": top10
    }


def holder_text(data):

    h = data["holders"]
    t = data["top10"]

    return f"{h} holders | Top10 {t}%"