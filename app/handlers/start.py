from aiogram import Router
from aiogram.types import Message
from aiogram.filters import CommandStart

from app.keyboards.user import start_kb
from app.content import START_TEXT

router = Router()


@router.message(CommandStart())
async def start_handler(message: Message):
    await message.answer(
        START_TEXT,
        reply_markup=start_kb()
    )