from aiogram.filters import CommandStart
from aiogram import Router
from aiogram.types import Message
from keyboards.reply import register_reply

start_router = Router()  # Nomini aniqroq qildik

@start_router.message(CommandStart())
async def start_handler(msg: Message):
    await msg.answer(
        f"Assalomu aleykum {msg.from_user.full_name}, botga xush kelibsiz!",
        reply_markup=register_reply()
    )