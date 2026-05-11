from aiogram import Router
from aiogram.types import Message
from aiogram.fsm.context import FSMContext
from aiogram import F
from app.keyboards.user import main_menu
from app.repositories.users import update_user_data

from app.states.onboarding import Onboarding

router = Router()


async def start_onboarding(message: Message, state: FSMContext):
    await message.answer("Введите ваш рост (см):")
    await state.set_state(Onboarding.height)

@router.message(Onboarding.height)
async def get_height(message: Message, state: FSMContext):
    if not message.text.isdigit():
        await message.answer("Введите рост числом. Например: 181")
        return

    await state.update_data(height=int(message.text))

    await message.answer("Введите ваш вес (кг):")
    await state.set_state(Onboarding.weight)


@router.message(Onboarding.weight)
async def get_weight(message: Message, state: FSMContext):
    if not message.text.isdigit():
        await message.answer("Введите вес числом. Например: 75")
        return

    await state.update_data(weight=int(message.text))

    await message.answer(
        "Сколько тренировок в неделю хотите?\n\n"
        "Введите число: 2, 3 или 4"
    )
    await state.set_state(Onboarding.workouts_per_week)

@router.message(Onboarding.workouts_per_week)

async def get_workouts_per_week(message: Message, state: FSMContext):

    if message.text not in ["2", "3", "4"]:

        await message.answer("Введите только 2, 3 или 4.")

        return

    await state.update_data(workouts_per_week=int(message.text))

    data = await state.get_data()

    await update_user_data(
    tg_id=message.from_user.id,
    height=data["height"],
    weight=data["weight"],
    workouts_per_week=data["workouts_per_week"]
)

    await message.answer(

        "Анкета заполнена ✅\n\n"

        f"Рост: {data['height']} см\n"

        f"Вес: {data['weight']} кг\n"

        f"Тренировок в неделю: {data['workouts_per_week']}\n\n"

        "Следующий шаг — сохраним это в базу данных.",

        reply_markup=main_menu

    )

    await state.clear()