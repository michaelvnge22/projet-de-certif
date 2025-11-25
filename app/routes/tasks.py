from fastapi import APIRouter, Depends, HTTPException
from sqlmodel import Session, select
from app.dependencies.auth import get_current_user
from app.models.task import Task
from app.models.user import User

from app.config import engine

router = APIRouter(prefix="/tasks", tags=["tasks"])

@router.post("/", response_model=Task)
def create_task(title: str, description: str | None = None, group_id: int | None = None, current_user: User = Depends(get_current_user)):
    with Session(engine) as session:
        task = Task(title=title, description=description, owner_id=current_user.id, group_id=group_id)
        session.add(task)
        session.commit()
        session.refresh(task)
        return task

@router.get("/", response_model=list[Task])
def list_tasks(current_user: User = Depends(get_current_user)):
    with Session(engine) as session:
        tasks = session.exec(select(Task).where(Task.owner_id == current_user.id)).all()
        return tasks

@router.put("/{task_id}", response_model=Task)
def update_task(task_id: int, title: str | None = None, description: str | None = None, status: str | None = None, deadline: str | None = None, current_user: User = Depends(get_current_user)):
    with Session(engine) as session:
        task = session.get(Task, task_id)
        if not task:
            raise HTTPException(status_code=404, detail="Tâche introuvable")
        if title: task.title = title
        if description: task.description = description
        if status: task.status = status
        if deadline: task.deadline = deadline
        session.add(task)
        session.commit()
        session.refresh(task)
        return task

@router.delete("/{task_id}")
def delete_task(task_id: int, current_user: User = Depends(get_current_user)):
    with Session(engine) as session:
        task = session.get(Task, task_id)
        if not task:
            raise HTTPException(status_code=404, detail="Tâche introuvable")
        session.delete(task)
        session.commit()
        return {"message": "Tâche supprimée"}
