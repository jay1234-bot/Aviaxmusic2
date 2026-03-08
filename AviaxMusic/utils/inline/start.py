from pyrogram.types import InlineKeyboardButton

import config
from AviaxMusic import app


def start_panel(_):
    buttons = [
        [
            InlineKeyboardButton(
                text=_["S_B_1"], url=f"https://t.me/{app.username}?startgroup=true"
            ),
            InlineKeyboardButton(text=_["S_B_2"], url=config.SUPPORT_GROUP),
        ],
    ]
    return buttons


def private_panel(_):
    buttons = [
        [
            InlineKeyboardButton(
                text=_["S_B_3"],  # Add me in a group
                url=f"https://t.me/{app.username}?startgroup=true",
            )
        ],
        [
            InlineKeyboardButton(
                text=_["S_B_4"],  # Help & command
                callback_data="settings_back_helper"
            )
        ],
        [
            InlineKeyboardButton(
                text=_["S_B_2"],  # Support group
                url=config.SUPPORT_GROUP
            ),
            InlineKeyboardButton(
                text=_["S_B_6"],  # Support channel
                url=config.SUPPORT_CHANNEL
            )
        ],
        [
            InlineKeyboardButton(
                text=_["S_B_5"],  # Owner
                user_id=config.OWNER_ID
            )
        ],
    ]
    return buttons
