from sqlalchemy import select
from app.database import async_session
from app.models import User


async def get_or_create_user(tg_id: int):
    async with async_session() as session:
        result = await session.execute(
            select(User).where(User.tg_id == tg_id)
        )
        user = result.scalar_one_or_none()

        if user:
            return user

        new_user = User(tg_id=tg_id)
        session.add(new_user)
        await session.commit()
        return new_user
    
async def update_user_data(
    tg_id: int,
    height: int,
    weight: int,
    workouts_per_week: int
):
    async with async_session() as session:
        result = await session.execute(
            select(User).where(User.tg_id == tg_id)
        )
        user = result.scalar_one()

        user.height = height
        user.weight = weight
        user.workouts_per_week = workouts_per_week

        await session.commit()