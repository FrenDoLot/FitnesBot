from sqlalchemy import select

from app.database import async_session
from app.models import Workout


async def create_workout(
    day_number: int,
    title: str,
    video_file_id: str,
    description: str,
):
    async with async_session() as session:
        workout = Workout(
            day_number=day_number,
            title=title,
            level="beginner",
            place="street",
            workout_type="free",
            video_file_id=video_file_id,
            description=description,
        )

        session.add(workout)
        await session.commit()
        await session.refresh(workout)

        return workout


async def get_workout_by_day(day_number: int):
    async with async_session() as session:
        result = await session.execute(
            select(Workout).where(Workout.day_number == day_number)
        )

        workout = result.scalar_one_or_none()
        return workout