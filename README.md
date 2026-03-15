# 🚀 QuestBoard

> A gamified task tracker built with **FastAPI + SQLAlchemy + SQLite + Alpine.js + Tailwind CSS**.

![Python](https://img.shields.io/badge/Python-3.12+-3776AB?style=for-the-badge&logo=python&logoColor=white)
![FastAPI](https://img.shields.io/badge/FastAPI-Backend-009688?style=for-the-badge&logo=fastapi&logoColor=white)
![SQLAlchemy](https://img.shields.io/badge/SQLAlchemy-ORM-D71F00?style=for-the-badge&logo=sqlalchemy&logoColor=white)
![SQLite](https://img.shields.io/badge/SQLite-DB-003B57?style=for-the-badge&logo=sqlite&logoColor=white)
![Alpine.js](https://img.shields.io/badge/Alpine.js-Frontend-8BC0D0?style=for-the-badge&logo=alpinedotjs&logoColor=white)
![Tailwind CSS](https://img.shields.io/badge/Tailwind_CSS-UI-06B6D4?style=for-the-badge&logo=tailwindcss&logoColor=white)
![Render](https://img.shields.io/badge/Render-Deploy-46E3B7?style=for-the-badge&logo=render&logoColor=0B0F19)

## ✨ Features

- 🧭 Quest dashboard with metrics: total, completed, in-progress, streak, and XP.
- 🛠 Full CRUD flow: create, complete, reopen, and delete quests.
- 🔎 Client-side filtering with Alpine.js: search, status, type, and difficulty.
- 🧩 Server-side rendered UI with Jinja2 + Tailwind CSS styling.
- 🗄 Local SQLite storage through SQLAlchemy 2.0.
- 🌐 JSON API endpoints for external integrations (`/api/...`).
- 🎨 SVG icons in the app UI (emoji used in README only).

## 🧱 Project Structure

```text
python-fastapi-quest-tracker/
├── app/
│   ├── routers/
│   │   ├── api.py
│   │   └── web.py
│   ├── crud.py
│   ├── database.py
│   ├── main.py
│   ├── models.py
│   └── schemas.py
├── static/
│   ├── css/styles.css
│   └── icons/*.svg
├── templates/
│   ├── base.html
│   └── index.html
├── data/
├── .gitignore
├── render.yaml
├── requirements.txt
└── README.md
```

## ⚙️ Local Setup

1. Go to the project directory:
   ```bash
   cd python-fastapi-quest-tracker
   ```
2. Create and activate a virtual environment:
   ```bash
   python -m venv .venv
   source .venv/bin/activate
   ```
3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
4. Start the app:
   ```bash
   uvicorn app.main:app --reload
   ```
5. Open:
   - UI: `http://127.0.0.1:8000`
   - API docs: `http://127.0.0.1:8000/docs`

## 🔌 API Routes

- `GET /api/quests` - list quests
- `POST /api/quests` - create quest
- `PATCH /api/quests/{quest_id}/toggle` - toggle completion status
- `DELETE /api/quests/{quest_id}` - delete quest
- `GET /api/stats` - fetch dashboard stats

## ☁️ Deploy on Render

`render.yaml` is included in the repository. You can deploy directly from this config.

[![Deploy to Render](https://render.com/images/deploy-to-render-button.svg)](https://render.com/deploy)
