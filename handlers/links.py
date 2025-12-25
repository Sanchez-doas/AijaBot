import asyncio
import uuid

from aiogram import Router, F
from aiogram.types import Message

from data.session_storage import session_storage
from services.info import get_info
from keyboards.format_inline import get_kb

router = Router()

@router.message(F.text.startswith('https://'))
async def answer_to_link(message: Message):
    user_id = message.from_user.id

    if session_storage.is_loading(user_id):
        await message.answer('Please, wait for a response to the previous request...')
        return

    session_storage.start_loading(user_id)
    try:
        info = await asyncio.to_thread(get_info, message.text)

        if not info:
            await message.answer("Invalid URL")
            return
        
        uid = str(uuid.uuid4())
        
        session_storage.save(uid,{
            'url':message.text
        })

        await message.answer_photo(
            photo=info['thumbnail'],
            caption=(
                f"<b>✏️ Title:</b> {info['title']}\n"
                f"<b>📺 Uploader:</b> {info['uploader']}\n"
                f"<b>⏳ Duration:</b> {info['duration']}\n"
            ),
            reply_markup=get_kb(info['formats'],uid)
        )
    finally:
        session_storage.end_loading(user_id)