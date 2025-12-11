from aiogram.types import InlineKeyboardMarkup, InlineKeyboardButton


test_inline_keyboard = InlineKeyboardMarkup(
    inline_keyboard=[
        [
            InlineKeyboardButton(text="Test 1", callback_data="test_1"),
            InlineKeyboardButton(text="Test 2", callback_data="test_2"),
        ],
        [
            InlineKeyboardButton(text="Test 3", callback_data="test_3"),
        ]
    ]
)

def emoji_keyboard():
    buttons = []
    return InlineKeyboardMarkup(
        inline_keyboard=[]
    )