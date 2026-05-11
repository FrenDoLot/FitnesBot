from aiogram.fsm.state import StatesGroup, State


class Onboarding(StatesGroup):
    height = State()
    weight = State()
    workouts_per_week = State()