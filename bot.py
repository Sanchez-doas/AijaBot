import asyncio

from aiogram import Bot, Dispatcher
from aiogram.enums import ParseMode
from aiogram.client.default import DefaultBotProperties

from config import settings
from handlers import start,help,links,callbacks

bot = Bot(
    token=settings.BOT_TOKEN,
    default=DefaultBotProperties(
        parse_mode = ParseMode.HTML
    ))
dp = Dispatcher()

dp.include_router(start.router)
dp.include_router(help.router)
dp.include_router(links.router)
dp.include_router(callbacks.router)

async def main():
    await dp.start_polling(bot)


if __name__ == '__main__':
    asyncio.run(main())