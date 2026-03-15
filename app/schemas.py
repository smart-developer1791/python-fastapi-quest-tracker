from datetime import date, datetime
from typing import Literal

from pydantic import BaseModel, ConfigDict, Field

QuestType = Literal["daily", "weekly", "one-time"]


class QuestBase(BaseModel):
    title: str = Field(min_length=1, max_length=120)
    description: str | None = Field(default=None, max_length=1000)
    quest_type: QuestType = "daily"
    difficulty: int = Field(default=1, ge=1, le=5)
    due_date: date | None = None


class QuestCreate(QuestBase):
    pass


class QuestRead(QuestBase):
    model_config = ConfigDict(from_attributes=True)

    id: int
    is_done: bool
    created_at: datetime
    completed_at: datetime | None


class QuestStats(BaseModel):
    total: int
    done: int
    open: int
    score: int
    completion_rate: float
    streak: int
