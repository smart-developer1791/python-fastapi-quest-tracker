from __future__ import annotations

from datetime import date, datetime, timedelta

from sqlalchemy import case, distinct, func, select
from sqlalchemy.orm import Session

from .models import Quest
from .schemas import QuestCreate, QuestStats


def list_quests(db: Session) -> list[Quest]:
    query = (
        select(Quest)
        .order_by(Quest.is_done.asc())
        .order_by(Quest.due_date.is_(None), Quest.due_date.asc())
        .order_by(Quest.created_at.desc())
    )
    return list(db.scalars(query).all())


def get_quest(db: Session, quest_id: int) -> Quest | None:
    return db.get(Quest, quest_id)


def create_quest(db: Session, payload: QuestCreate) -> Quest:
    quest = Quest(
        title=payload.title.strip(),
        description=(payload.description or "").strip() or None,
        quest_type=payload.quest_type,
        difficulty=payload.difficulty,
        due_date=payload.due_date,
    )
    db.add(quest)
    db.commit()
    db.refresh(quest)
    return quest


def toggle_quest(db: Session, quest_id: int) -> Quest | None:
    quest = get_quest(db, quest_id)
    if quest is None:
        return None

    quest.is_done = not quest.is_done
    quest.completed_at = datetime.utcnow() if quest.is_done else None

    db.commit()
    db.refresh(quest)
    return quest


def delete_quest(db: Session, quest_id: int) -> bool:
    quest = get_quest(db, quest_id)
    if quest is None:
        return False

    db.delete(quest)
    db.commit()
    return True


def _calculate_streak(completed_days: set[date]) -> int:
    if not completed_days:
        return 0

    cursor = date.today()
    if cursor not in completed_days and (cursor - timedelta(days=1)) in completed_days:
        cursor = cursor - timedelta(days=1)

    streak = 0
    while cursor in completed_days:
        streak += 1
        cursor = cursor - timedelta(days=1)
    return streak


def get_stats(db: Session) -> QuestStats:
    total = db.scalar(select(func.count()).select_from(Quest)) or 0
    done = db.scalar(select(func.count()).select_from(Quest).where(Quest.is_done.is_(True))) or 0
    open_items = total - done

    score_stmt = select(
        func.coalesce(
            func.sum(case((Quest.is_done.is_(True), Quest.difficulty * 10), else_=0)),
            0,
        )
    )
    score = db.scalar(score_stmt) or 0

    completion_rate = round((done / total) * 100, 1) if total else 0.0

    completed_dates_raw = db.scalars(
        select(distinct(func.date(Quest.completed_at))).where(Quest.completed_at.is_not(None))
    ).all()
    completed_days = {
        date.fromisoformat(day_str)
        for day_str in completed_dates_raw
        if isinstance(day_str, str)
    }

    return QuestStats(
        total=total,
        done=done,
        open=open_items,
        score=score,
        completion_rate=completion_rate,
        streak=_calculate_streak(completed_days),
    )
