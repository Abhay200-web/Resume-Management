from fastapi import FastAPI, Request
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from app.database.db import engine
from app.database import models
from app.routers import candidate_routes

models.Base.metadata.create_all(bind=engine)

app = FastAPI(title="Mini Resume Management API")

app.mount("/static", StaticFiles(directory="app/static"), name="static")

templates = Jinja2Templates(directory="app/templates")

app.include_router(candidate_routes.router)

@app.get("/")
def home(request: Request):
    return templates.TemplateResponse("index.html", {"request": request})
