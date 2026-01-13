from fastapi import FastAPI, Request, Form
from fastapi.templating import Jinja2Templates
from fastapi.responses import RedirectResponse, HTMLResponse
from app.db import init_db
from app.routers import tasks
from app import crud

app = FastAPI()

app.include_router(tasks.router)

@app.get("/", response_class=HTMLResponse)
def home():
    with open("app/templates/tasks.html", "r") as f:
        return f.read()

@app.on_event("startup")
def startup():
    init_db()

