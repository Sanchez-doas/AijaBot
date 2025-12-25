import asyncio
from pathlib import Path

from aiogram import Router, F
from aiogram.types import CallbackQuery, FSInputFile

from data.session_storage import session_storage
from services.download import download

router = Router()

@router.callback_query(F.data)
async def send_file(callback: CallbackQuery):
    await callback.answer()
    user_id = callback.from_user.id

    if session_storage.is_loading(user_id):
        await callback.message.answer('Please, wait for a response to the previous request...')
        return
    
    msg = await callback.message.answer('⏳ Download has started...')

    session_storage.start_loading(user_id)

    uid,file_format = callback.data.split(';')
    url = session_storage.pop(uid)['url']

    file_path = await asyncio.to_thread(download,url,file_format)

    await msg.edit_text("📨 Sending...")
    await callback.message.answer_document(FSInputFile(file_path.resolve()))
    await msg.edit_text("✅ Sent")

    file_path.unlink()
    await callback.message.delete()

    session_storage.end_loading(user_id)