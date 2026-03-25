from config.config import ADMIN_ID
from modules.vip import is_vip


async def is_admin(user_id: int):

    return user_id == ADMIN_ID


async def check_vip(user_id: int):

    vip = await is_vip(user_id)

    return vip