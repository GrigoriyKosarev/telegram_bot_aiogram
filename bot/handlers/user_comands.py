from aiogram import Router, F
from aiogram.filters import CommandStart
from aiogram.types import Message, CallbackQuery

from bot.keyboards.inline import test_inline_keyboard
from bot.keyboards.reply import test_keyboard

router = Router()


@router.message(CommandStart())
async def start(message: Message):
    # await message.answer(f"Hello {message.from_user.first_name}", reply_markup=test_keyboard)
    await message.answer(f"Hello {message.from_user.first_name}", reply_markup=test_inline_keyboard)

@router.callback_query(F.data=='test_1')
async def test_1(query: CallbackQuery):
    await query.message.answer(text=f"test_1 clicked")