from aiogram.types import ReplyKeyboardMarkup,KeyboardButton,InlineKeyboardMarkup,InlineKeyboardButton


birinchi_menu=ReplyKeyboardMarkup(
    keyboard=[
        [KeyboardButton(text="IT haqida"),KeyboardButton(text="IT kurslarimiz")]
    ],
    resize_keyboard=True
)


kurslarimiz=InlineKeyboardMarkup(
    inline_keyboard=[
        [InlineKeyboardButton(text="Foundation",callback_data="found"),InlineKeyboardButton(text="Komputer savodxonligi",callback_data="komp")],
        [InlineKeyboardButton(text="Frontend",callback_data="front"),InlineKeyboardButton(text="Backend",callback_data="back")],
    ]
)