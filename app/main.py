from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from fastapi import Request
from app.config import init_db
from app.routes.auth import auth_router, frontend_router
from app.routes import users, groups, tasks

app = FastAPI()

app.include_router(auth_router)
app.include_router(frontend_router)
app.include_router(users.router)
app.include_router(groups.router)
app.include_router(tasks.router)    

# liens Jinja2
templates = Jinja2Templates(directory="app/templates")

# Le Static files
app.mount("/static", StaticFiles(directory="app/static"), name="static")


@app.on_event("startup")
def on_startup():
    init_db()

@app.get("/")
def home(request: Request):
    return templates.TemplateResponse("base.html", {"request": request})