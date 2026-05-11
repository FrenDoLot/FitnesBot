from aiogram import Router, F
from aiogram.types import Message, CallbackQuery
from aiogram.filters import Command
from aiogram.fsm.context import FSMContext

from app.config import ADMIN_ID
from app.keyboards.admin import admin_menu_kb
from app.states.admin import AddWorkout
from app.repositories.workouts import create_workout

router = Router()


def is_admin(user_id: int) -> bool:
    return user_id == ADMIN_ID


@router.message(Command("admin"))
async def admin_panel(message: Message):
    if not is_admin(message.from_user.id):
        await message.answer("⛔ У вас нет доступа к админке.")
        return

    await message.answer(
        "Админ-панель ⚙️",
        reply_markup=admin_menu_kb()
    )


@router.callback_query(F.data == "admin_add_workout")
async def admin_add_workout(callback: CallbackQuery, state: FSMContext):
    if not is_admin(callback.from_user.id):
        await callback.answer("Нет доступа", show_alert=True)
        return

    await callback.message.answer("Введите номер дня тренировки:")
    await state.set_state(AddWorkout.day_number)

    await callback.answer()

@router.message(AddWorkout.day_number)
async def add_workout_day(message: Message, state: FSMContext):
    if not is_admin(message.from_user.id):
        return

    if not message.text.isdigit():
        await message.answer("Введите номер дня числом. Например: 1")
        return

    await state.update_data(day_number=int(message.text))

    await message.answer("Введите название тренировки:")
    await state.set_state(AddWorkout.title)


@router.message(AddWorkout.title)
async def add_workout_title(message: Message, state: FSMContext):
    if not is_admin(message.from_user.id):
        return

    await state.update_data(title=message.text)

    await message.answer("Отправьте видео тренировки:")
    await state.set_state(AddWorkout.video)


@router.message(AddWorkout.video)
async def add_workout_video(message: Message, state: FSMContext):
    if not is_admin(message.from_user.id):
        return

    if not message.video:
        await message.answer("Нужно отправить именно видео.")
        return

    await state.update_data(video_file_id=message.video.file_id)

    await message.answer("Теперь отправьте описание тренировки текстом:")
    await state.set_state(AddWorkout.description)

@router.message(AddWorkout.description)

async def add_workout_description(message: Message, state: FSMContext):

    if not is_admin(message.from_user.id):

        return

    data = await state.get_data()

    await create_workout(

        day_number=data["day_number"],

        title=data["title"],

        video_file_id=data["video_file_id"],

        description=message.text,

    )

    await message.answer(

        "✅ Тренировка сохранена!\n\n"

        f"День: {data['day_number']}\n"

        f"Название: {data['title']}"

    )

    await state.clear()