import asyncio

from modules.result import get_calls
from modules.scanner import get_price
from modules.stats import add_win, add_loss


async def result_tracker():

    while True:

        try:

            calls = get_calls()

            for token, start_mc in list(calls.items()):

                current = await get_price(token)

                if current == 0:
                    continue

                mult = current / start_mc

                if mult >= 2:

                    await add_win(mult)

                    calls.pop(token)

                elif mult <= 0.5:

                    await add_loss()

                    calls.pop(token)

        except Exception as e:

            print("RESULT ERROR", e)

        await asyncio.sleep(120)