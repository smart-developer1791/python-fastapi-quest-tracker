from datetime import datetime
from pathlib import Path

from fastapi import APIRouter, Depends, Form, Request
from fastapi.responses import HTMLResponse, RedirectResponse
from fastapi.templating import Jinja2Templates
from sqlalchemy.orm import Session

from .. import crud
from ..database import get_db
from ..schemas import QuestCreate

router = APIRouter(tags=["web"])

BASE_DIR = Path(__file__).resolve().parent.parent.parent
templates = Jinja2Templates(directory=str(BASE_DIR / "templates"))

VALID_TYPES = {"daily", "weekly", "one-time"}


@router.get("/", response_class=HTMLResponse)
def dashboard(request: Request, db: Session = Depends(get_db)) -> HTMLResponse:
    quests = crud.list_quests(db)
    stats = crud.get_stats(db)
    return templates.TemplateResponse(
        "index.html",
        {
            "request": request,
            "quests": quests,
            "stats": stats,
            "today": datetime.utcnow().date(),
        },
    )


@router.post("/quests")
def create_quest(
    title: str = Form(...),
    description: str = Form(""),
    quest_type: str = Form("daily"),
    difficulty: int = Form(1),
    due_date: str = Form(""),
    db: Session = Depends(get_db),
) -> RedirectResponse:
    clean_title = title.strip()
    if not clean_title:
        return RedirectResponse(url="/", status_code=303)

    due = None
    if due_date:
        try:
            due = datetime.strptime(due_date, "%Y-%m-%d").date()
        except ValueError:
            due = None

    payload = QuestCreate(
        title=clean_title,
        description=description.strip() or None,
        quest_type=quest_type if quest_type in VALID_TYPES else "daily",
        difficulty=max(1, min(int(difficulty), 5)),
        due_date=due,
    )
    crud.create_quest(db, payload)
    return RedirectResponse(url="/", status_code=303)


@router.post("/quests/{quest_id}/toggle")
def toggle_quest(quest_id: int, db: Session = Depends(get_db)) -> RedirectResponse:
    crud.toggle_quest(db, quest_id)
    return RedirectResponse(url="/", status_code=303)


@router.post("/quests/{quest_id}/delete")
def delete_quest(quest_id: int, db: Session = Depends(get_db)) -> RedirectResponse:
    crud.delete_quest(db, quest_id)
    return RedirectResponse(url="/", status_code=303)
