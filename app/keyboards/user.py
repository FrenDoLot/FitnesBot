from aiogram.types import InlineKeyboardMarkup, InlineKeyboardButton


def start_kb():
    return InlineKeyboardMarkup(
        inline_keyboard=[
            [
                InlineKeyboardButton(
                    text="🔥 Начать бесплатно",
                    callback_data="start_free"
                )
            ]
        ]
    )


def next_workout_kb():
    return InlineKeyboardMarkup(
        inline_keyboard=[
            [
                InlineKeyboardButton(
                    text="➡️ Следующая тренировка",
                    callback_data="next_workout"
                )
            ]
        ]
    )


def after_free_kb():
    return InlineKeyboardMarkup(
        inline_keyboard=[
            [
                InlineKeyboardButton(
                    text="💬 Написать Даниле",
                    url="https://t.me/Amo_Bellator"
                )
            ]
        ]
    )