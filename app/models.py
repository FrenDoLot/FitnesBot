from datetime import datetime
from sqlalchemy import String, Integer, Boolean, DateTime, ForeignKey, Text
from sqlalchemy.orm import Mapped, mapped_column

from app.database import Base


class User(Base):
    __tablename__ = "users"

    id: Mapped[int] = mapped_column(primary_key=True)
    tg_id: Mapped[int] = mapped_column(unique=True, index=True)

    name: Mapped[str | None] = mapped_column(String(255), nullable=True)
    height: Mapped[int | None] = mapped_column(Integer, nullable=True)
    weight: Mapped[int | None] = mapped_column(Integer, nullable=True)

    level: Mapped[str | None] = mapped_column(String(50), nullable=True)  # beginner/amateur/pro
    place: Mapped[str | None] = mapped_column(String(50), nullable=True)  # street/gym

    workouts_per_week: Mapped[int | None] = mapped_column(Integer, nullable=True)

    is_subscriber: Mapped[bool] = mapped_column(Boolean, default=False)
    created_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow)


class Workout(Base):
    __tablename__ = "workouts"

    id: Mapped[int] = mapped_column(primary_key=True)

    day_number: Mapped[int] = mapped_column(Integer)
    level: Mapped[str] = mapped_column(String(50))
    place: Mapped[str] = mapped_column(String(50))
    workout_type: Mapped[str] = mapped_column(String(50))
    title: Mapped[str] = mapped_column(String(255))

    video_file_id: Mapped[str] = mapped_column(Text)
    description: Mapped[str] = mapped_column(Text)

    created_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow)


class UserProgress(Base):
    __tablename__ = "user_progress"

    id: Mapped[int] = mapped_column(primary_key=True)

    user_id: Mapped[int] = mapped_column(ForeignKey("users.id"))
    workout_id: Mapped[int] = mapped_column(ForeignKey("workouts.id"))

    completed_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow)