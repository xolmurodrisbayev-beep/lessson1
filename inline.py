from aiogram.types import InlineKeyboardMarkup, InlineKeyboardButton

language_keybard=InlineKeyboardMarkup(inline_keyboard=[
    [
        InlineKeyboardButton(text="UZ", callback_data="lang_uz"),
        InlineKeyboardButton(text="RU", callback_data="lang_ru"),
        InlineKeyboardButton(text="ENG", callback_data="lang_en")
    ]
])

like_keyboard=InlineKeyboardMarkup(inline_keyboard=[
    [
        InlineKeyboardButton(text="👍",callback_data="like yes"),
        InlineKeyboardButton(text="👎",callback_data="like no"),

    ]
])