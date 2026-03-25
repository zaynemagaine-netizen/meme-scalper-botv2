import asyncio

from aiogram import Bot

from config.config import CALLS_CHANNEL, VIP_CHANNEL

from modules.scanner import scan_token, format_scan
from modules.stats import add_call
from modules.history import save_history
from modules.result import save_call


# =========================
# AUTO CALL LOOP
# =========================

async def auto_calls(bot: Bot):

    while True:

        try:

            data = await scan_token()

            if not data:

                await asyncio.sleep(30)
                continue

            text = format_scan(data)

            token = data["token"]
            mc = data["mc"]
            liq = data["liq"]
            pump = data["pump"]["score"]

            # save stats

            await add_call()

            # save history

            await save_history(
                token,
                mc,
                liq
            )

            # save for result tracker

            save_call(
                token,
                mc
            )

            # =====================
            # VIP FILTER
            # =====================

            if pump >= 80:

                await bot.send_message(
                    VIP_CHANNEL,
                    "💎 VIP CALL\n\n" + text
                )

            elif pump >= 60:

                await bot.send_message(
                    VIP_CHANNEL,
                    "⭐ VIP FIRST\n\n" + text
                )

                await bot.send_message(
                    CALLS_CHANNEL,
                    text
                )

            else:

                await bot.send_message(
                    CALLS_CHANNEL,
                    text
                )

        except Exception as e:

            print("AUTO CALL ERROR:", e)

        await asyncio.sleep(60)