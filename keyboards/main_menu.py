from aiogram.types import ReplyKeyboardMarkup, KeyboardButton


main_menu = ReplyKeyboardMarkup(
    keyboard=[
        [
            KeyboardButton(text="🛍 Mahsulotlar"),
            KeyboardButton(text="🧺 Savatcha")
        ],
        [
            KeyboardButton(text="📦 Buyurtmalar"),
            KeyboardButton(text="ℹ️ Yordam")
        ]
    ],
    resize_keyboard=True
)