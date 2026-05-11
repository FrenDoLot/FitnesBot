import time

from aiogram import Router, F
from aiogram.types import CallbackQuery

from app.config import WAIT_SECONDS
from app.keyboards.user import next_workout_kb, after_free_kb
from app.content import AFTER_FREE_TEXT, NO_WORKOUT_TEXT
from app.repositories.workouts import get_workout_by_day

router = Router()

# user_id -> {"current_day": int, "last_time": float}
user_progress = {}


async def send_workout(callback: CallbackQuery, day_number: int):
    workout = await get_workout_by_day(day_number)

    if not workout:
        await callback.message.answer(NO_WORKOUT_TEXT)
        return

    caption = (
    f"🏙️ Улица\n\n"
    f"💪 День {workout.day_number}\n\n"
    f"{workout.title}\n\n"
    f"{workout.description}"
)

    await callback.message.answer_video(
        video=workout.video_file_id,
        caption=caption,
        reply_markup=next_workout_kb()
    )


@router.callback_query(F.data == "start_free")
async def start_free(callback: CallbackQuery):
    user_progress[callback.from_user.id] = {
        "current_day": 1,
        "last_time": time.time(),
    }

    await send_workout(callback, 1)
    await callback.answer()


@router.callback_query(F.data == "next_workout")
async def next_workout(callback: CallbackQuery):
    user_id = callback.from_user.id

    if user_id not in user_progress:
        await callback.message.answer("Сначала нажми «🔥 Начать бесплатно».")
        await callback.answer()
        return

    progress = user_progress[user_id]

    # Если уже прошёл 3 дня — показываем продающее сообщение
    if progress["current_day"] >= 3:
        await callback.message.answer(
            AFTER_FREE_TEXT,
            reply_markup=after_free_kb()
        )
        await callback.answer()
        return

    # Проверяем, прошло ли нужное время
    elapsed = time.time() - progress["last_time"]

    if elapsed < WAIT_SECONDS:
        remaining = int(WAIT_SECONDS - elapsed)

        if WAIT_SECONDS >= 24 * 60 * 60:
            await callback.message.answer(
                "⏳ Следующая бесплатная тренировка будет доступна завтра."
            )
        else:
            await callback.message.answer(
                f"⏳ Для теста подожди ещё {remaining} сек."
            )

        await callback.answer()
        return

    # Открываем следующую тренировку
    next_day = progress["current_day"] + 1

    progress["current_day"] = next_day
    progress["last_time"] = time.time()

    if next_day <= 3:
        await send_workout(callback, next_day)
    else:
        await callback.message.answer(
            AFTER_FREE_TEXT,
            reply_markup=after_free_kb()
        )

    await callback.answer()