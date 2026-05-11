from aiogram.types import InlineKeyboardMarkup, InlineKeyboardButton


def admin_menu_kb():
    return InlineKeyboardMarkup(
        inline_keyboard=[
            [
                InlineKeyboardButton(
                    text="➕ Добавить тренировку",
                    callback_data="admin_add_workout"
                )
            ]
        ]
    )