from aiogram.fsm.state import StatesGroup, State


class AddWorkout(StatesGroup):
    day_number = State()
    title = State()
    video = State()
    description = State()