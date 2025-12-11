from aiogram.types import ReplyKeyboardMarkup, KeyboardButton

test_keyboard = ReplyKeyboardMarkup(
    keyboard=[
        [
            KeyboardButton(text="Test 1"),
            KeyboardButton(text="Test 2"),
        ],
        [
            KeyboardButton(text="Test 3"),
        ]
    ],
    resize_keyboard=True,
    input_field_placeholder="Press button",
    selective=True,
)