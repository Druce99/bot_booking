import asyncio
import logging
from aiogram import Bot, Dispatcher
from config_reader import config
from aiogram.fsm.storage.memory import MemoryStorage
from handlers import start, booking



async def main():
    logging.basicConfig(level=logging.INFO)
    bot = Bot(token=config.bot_token.get_secret_value())
    dp = Dispatcher(storage=MemoryStorage())
    dp.include_router(start.router)
    dp.include_router(booking.router)
    await dp.start_polling(bot)
    
if __name__=="__main__":
    asyncio.run(main())