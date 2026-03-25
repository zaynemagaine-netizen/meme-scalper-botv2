import random


def smart_score():

    return random.randint(0, 5)


def smart_text(score):

    if score == 0:
        return "None"

    if score == 1:
        return "1 wallet"

    if score <= 3:
        return f"{score} wallets"

    return f"{score}+ whales"