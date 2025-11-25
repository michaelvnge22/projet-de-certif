from fastapi import APIRouter, Depends, HTTPException, Request
from sqlmodel import Session, select
from app.models.user import User
from app.schemas.user import UserCreate, UserLogin, UserRead
from app.utils.security import hash_password, verify_password, create_access_token
from app.config import engine
from fastapi.templating import Jinja2Templates

templates = Jinja2Templates(directory="app/templates")

# Router API (authentification)
auth_router = APIRouter(prefix="/auth", tags=["auth"])

@auth_router.post("/register", response_model=UserRead)
def register(user: UserCreate):
    with Session(engine) as session:
        existing = session.exec(select(User).where(User.email == user.email)).first()
        if existing:
            raise HTTPException(status_code=400, detail="Email déjà utilisé")
        db_user = User(
            username=user.username,
            email=user.email,
            hashed_password=hash_password(user.password)
        )
        session.add(db_user)
        session.commit()
        session.refresh(db_user)
        return db_user

@auth_router.post("/login")
def login(user: UserLogin):
    with Session(engine) as session:
        db_user = session.exec(select(User).where(User.email == user.email)).first()
        if not db_user or not verify_password(user.password, db_user.hashed_password):
            raise HTTPException(status_code=401, detail="Identifiants invalides")
        token = create_access_token({"sub": str(db_user.id)})
        return {"access_token": token, "token_type": "bearer"}


# Router frontend (pages HTML)
frontend_router = APIRouter(tags=["frontend"])

@frontend_router.get("/login")
def login_page(request: Request):
    return templates.TemplateResponse("login.html", {"request": request})

@frontend_router.get("/register")
def register_page(request: Request):
    return templates.TemplateResponse("register.html", {"request": request})

@frontend_router.get("/dashboard")
def dashboard_page(request: Request):
    user = {"username": "Michaël", "email": "test@example.com"}
    groups = [{"name": "DevMk", "description": "Backend developers"}]
    tasks = [{"title": "Créer API", "status": "pending"}]
    return templates.TemplateResponse(
        "dashboard.html",
        {"request": request, "user": user, "groups": groups, "tasks": tasks}
    )
