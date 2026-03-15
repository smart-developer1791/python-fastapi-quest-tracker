from pathlib import Path

from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles

from .database import Base, engine
from .routers import api, web

BASE_DIR = Path(__file__).resolve().parent.parent

app = FastAPI(
    title="QuestBoard",
    description="Gamified quest tracker with FastAPI, SQLite, Alpine.js and Tailwind.",
    version="1.0.0",
)

app.mount("/static", StaticFiles(directory=str(BASE_DIR / "static")), name="static")


@app.on_event("startup")
def on_startup() -> None:
    Base.metadata.create_all(bind=engine)


@app.get("/health", tags=["system"])
def healthcheck() -> dict[str, str]:
    return {"status": "ok"}


app.include_router(web.router)
app.include_router(api.router)
