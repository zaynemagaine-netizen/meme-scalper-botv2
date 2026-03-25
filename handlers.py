from aiogram import Router
from aiogram.types import Message

from modules.scanner import scan_token, format_scan
from modules.wallet import save_wallet, get_wallet
from modules.vip import is_vip
from modules.stats import get_stats
from modules.history import get_history

router = Router()


# =========================
# START / MENU
# =========================

@router.message(lambda m: m.text == "/start")
async def start_menu(message: Message):

    text = (
        "MEME SCALPER BOT\n\n"
        "Use menu buttons"
    )

    await message.answer(text)


# =========================
# SCANNER
# =========================

@router.message(lambda m: m.text == "📡 Scanner")
async def scanner_menu(message: Message):

    data = await scan_token()

    if not data:
        await message.answer("No token found")
        return

    text = format_scan(data)

    await message.answer(text)


# =========================
# WALLET
# =========================

@router.message(lambda m: m.text == "💰 Wallet")
async def wallet_menu(message: Message):

    wallet = await get_wallet(message.from_user.id)

    if wallet:

        await message.answer(
            f"Wallet:\n{wallet}"
        )

    else:

        await message.answer(
            "Send wallet address"
        )


@router.message(lambda m: m.text and len(m.text) > 30)
async def save_user_wallet(message: Message):

    await save_wallet(
        message.from_user.id,
        message.text
    )

    await message.answer("Wallet saved")


# =========================
# VIP
# =========================

@router.message(lambda m: m.text == "⭐ VIP")
async def vip_menu(message: Message):

    vip = await is_vip(message.from_user.id)

    if vip:

        await message.answer(
            "VIP ACTIVE"
        )

    else:

        await message.answer(
            "VIP required\nUse /pay"
        )


# =========================
# STATS
# =========================

@router.message(lambda m: m.text == "📊 Stats")
async def stats_menu(message: Message):

    calls, wins, losses, x2, x5, x10, best = await get_stats()

    total = wins + losses

    if total == 0:
        rate = 0
    else:
        rate = round((wins / total) * 100, 1)

    text = (
        "BOT STATS\n\n"
        f"Calls: {calls}\n"
        f"Wins: {wins}\n"
        f"Losses: {losses}\n"
        f"Winrate: {rate}%\n\n"
        f"x2: {x2}\n"
        f"x5: {x5}\n"
        f"x10: {x10}\n"
        f"Best: {best}x"
    )

    await message.answer(text)


# =========================
# HISTORY
# =========================

@router.message(lambda m: m.text == "📜 History")
async def history_menu(message: Message):

    rows = await get_history()

    if not rows:

        await message.answer("No calls yet")
        return

    text = "Last calls:\n\n"

    for r in rows:

        text += f"{r[0]} | MC {r[1]} | LIQ {r[2]}\n"

    await message.answer(text)


# =========================
# SETTINGS
# =========================

@router.message(lambda m: m.text == "⚙ Settings")
async def settings_menu(message: Message):

    await message.answer(
        "Settings soon"
    )