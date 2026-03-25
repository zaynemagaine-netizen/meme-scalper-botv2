from config.config import PAYMENT_WALLET, VIP_PRICES


def get_payment_text():

    text = (
        "💳 VIP Payments\n\n"
        f"Wallet:\n{PAYMENT_WALLET}\n\n"
        "Prices:\n"
        f"1 Week = {VIP_PRICES['week']} SOL\n"
        f"1 Month = {VIP_PRICES['month']} SOL\n"
        f"1 Year = {VIP_PRICES['year']} SOL\n\n"
        "Send SOL then contact admin"
    )

    return text