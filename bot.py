import asyncio
from aiogram import Bot, Dispatcher
from handlers.start import start_router
from handlers.register import register_router

async def main():
    bot = Bot(token="8874275028:AAHkA_V4yivgLtefcACss5Fc-bNqhNCxMJE")
    dp = Dispatcher()

    dp.include_router(start_router)
    dp.include_router(register_router)

    print("Bot ishga tushdi...")
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())