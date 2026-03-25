import random


def pump_score():

    score = random.randint(1, 100)

    if score < 30:
        trend = "Weak"

    elif score < 60:
        trend = "Normal"

    elif score < 80:
        trend = "Strong"

    else:
        trend = "Very Strong"

    return {
        "score": score,
        "trend": trend
    }