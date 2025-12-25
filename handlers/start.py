import asyncio

from aiogram import Router, F
from aiogram.types import Message
from aiogram.filters import CommandStart

from data.text import start_text

router = Router()

@router.message(CommandStart())
async def cmd_start(message: Message):
    await message.answer(start_text)