from aiogram.types import ReplyKeyboardMarkup, KeyboardButton


def main_menu():

    kb = ReplyKeyboardMarkup(
        keyboard=[
            [KeyboardButton(text="📡 Scanner")],
            [KeyboardButton(text="⭐ VIP"), KeyboardButton(text="💰 Wallet")],
            [KeyboardButton(text="📊 Stats"), KeyboardButton(text="⚙ Settings")]
        ],
        resize_keyboard=True
    )

    return kb