from datetime import datetime, timezone

from sqlalchemy import Column, JSON
from sqlmodel import Field, SQLModel


def _utcnow() -> datetime:
    return datetime.now(timezone.utc)


class User(SQLModel, table=True):
    """Domain-agnostic identity. Domain-specific baseline metrics live in
    per-domain profile tables (e.g. FitnessProfile) so this table stays
    reusable across fitness, finance, cooking, etc."""

    id: int | None = Field(default=None, primary_key=True)
    phone_number: str = Field(unique=True, index=True)
    is_verified: bool = Field(default=False)
    created_at: datetime = Field(default_factory=_utcnow)


class FitnessProfile(SQLModel, table=True):
    __tablename__ = "fitness_profile"

    id: int | None = Field(default=None, primary_key=True)
    user_id: int = Field(foreign_key="user.id", unique=True, index=True)
    units: str = Field(default="lbs")
    current_split: str | None = Field(default=None)
    created_at: datetime = Field(default_factory=_utcnow)


class Exercise(SQLModel, table=True):
    """Shared canonical exercise catalog, not user-scoped."""

    id: int | None = Field(default=None, primary_key=True)
    canonical_name: str = Field(unique=True, index=True)
    aliases: list[str] = Field(default_factory=list, sa_column=Column(JSON))


class WorkoutSession(SQLModel, table=True):
    __tablename__ = "workout_session"

    id: int | None = Field(default=None, primary_key=True)
    user_id: int = Field(foreign_key="user.id", index=True)
    started_at: datetime = Field(default_factory=_utcnow)
    ended_at: datetime | None = Field(default=None)
    notes: str | None = Field(default=None)


class WorkoutLog(SQLModel, table=True):
    """One row per exercise entry within a session, e.g. 'bench 225x5x3 rpe8'."""

    __tablename__ = "workout_log"

    id: int | None = Field(default=None, primary_key=True)
    session_id: int = Field(foreign_key="workout_session.id", index=True)
    exercise_id: int = Field(foreign_key="exercise.id", index=True)
    sets: int
    reps: int
    weight: float
    rpe: float | None = Field(default=None)
    logged_at: datetime = Field(default_factory=_utcnow)
