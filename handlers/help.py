import asyncio

from aiogram import Router, F
from aiogram.types import Message
from aiogram.filters import Command

from data.text import help_text

router = Router()

@router.message(Command('help'))
async def cmd_help(message: Message):
    await message.answer(help_text)