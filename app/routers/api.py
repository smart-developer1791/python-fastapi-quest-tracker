from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from .. import crud
from ..database import get_db
from ..schemas import QuestCreate, QuestRead, QuestStats

router = APIRouter(prefix="/api", tags=["api"])


@router.get("/quests", response_model=list[QuestRead])
def get_quests(db: Session = Depends(get_db)) -> list[QuestRead]:
    return crud.list_quests(db)


@router.post("/quests", response_model=QuestRead, status_code=status.HTTP_201_CREATED)
def create_quest(payload: QuestCreate, db: Session = Depends(get_db)) -> QuestRead:
    return crud.create_quest(db, payload)


@router.patch("/quests/{quest_id}/toggle", response_model=QuestRead)
def toggle_quest(quest_id: int, db: Session = Depends(get_db)) -> QuestRead:
    quest = crud.toggle_quest(db, quest_id)
    if quest is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Quest not found")
    return quest


@router.delete("/quests/{quest_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_quest(quest_id: int, db: Session = Depends(get_db)) -> None:
    deleted = crud.delete_quest(db, quest_id)
    if not deleted:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Quest not found")


@router.get("/stats", response_model=QuestStats)
def get_stats(db: Session = Depends(get_db)) -> QuestStats:
    return crud.get_stats(db)
