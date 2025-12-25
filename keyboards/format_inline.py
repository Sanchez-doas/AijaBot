import uuid

from aiogram.types import InlineKeyboardButton, InlineKeyboardMarkup

from data.session_storage import session_storage

def get_kb(formats: dict[int, str],uid: str):
    items = list(formats.items())
    mid = len(items) // 2
    

    return InlineKeyboardMarkup(
        inline_keyboard=[
            [
                InlineKeyboardButton(
                    text=f'💾 {height}p',
                    callback_data=f"{uid};{format_id}"
                )
                for height, format_id in items[:mid]
            ],
            [
                InlineKeyboardButton(
                    text=f'💾 {height}p',
                    callback_data=f"{uid};{format_id}"
                )
                for height, format_id in items[mid:]
            ],
            [
                InlineKeyboardButton(
                    text='🎤 Audio',
                    callback_data=f"{uid};audio"
                )
            ]
        ]
    )
