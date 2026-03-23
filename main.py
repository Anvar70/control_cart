import asyncio
import os
from aiogram import Bot, Dispatcher
from dotenv import load_dotenv

# handler import
from handlers.start import router as start_router

# .env yuklash
load_dotenv()
BOT_TOKEN = os.getenv("BOT_TOKEN")

# bot va dispatcher
bot = Bot(token=BOT_TOKEN)
dp = Dispatcher()

# router ulash
dp.include_router(start_router)


async def main():
    print("Bot is starting...")
    await dp.start_polling(bot)


if __name__ == "__main__":
    asyncio.run(main())