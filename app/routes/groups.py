from fastapi import APIRouter, Depends, HTTPException
from sqlmodel import Session, select
from app.dependencies.auth import get_current_user
from app.models.group import Group, GroupUserLink
from app.models.user import User
from app.config import engine

router = APIRouter(prefix="/groups", tags=["groups"])

@router.post("/", response_model=Group)
def create_group(name: str, description: str | None = None, current_user: User = Depends(get_current_user)):
    with Session(engine) as session:
        group = Group(name=name, description=description)
        session.add(group)
        session.commit()
        session.refresh(group)

        # Ajouter le créateur comme membre
        link = GroupUserLink(user_id=current_user.id, group_id=group.id)
        session.add(link)
        session.commit()
        return group

@router.get("/", response_model=list[Group])
def list_groups(current_user: User = Depends(get_current_user)):
    with Session(engine) as session:
        groups = session.exec(select(Group)).all()
        return groups

@router.post("/{group_id}/add_user/{user_id}")
def add_user_to_group(group_id: int, user_id: int, current_user: User = Depends(get_current_user)):
    with Session(engine) as session:
        link = GroupUserLink(user_id=user_id, group_id=group_id)
        session.add(link)
        session.commit()
        return {"message": "Utilisateur ajouté au groupe"}

@router.delete("/{group_id}/remove_user/{user_id}")
def remove_user_from_group(group_id: int, user_id: int, current_user: User = Depends(get_current_user)):
    with Session(engine) as session:
        link = session.exec(
            select(GroupUserLink).where(GroupUserLink.group_id == group_id, GroupUserLink.user_id == user_id)
        ).first()
        if not link:
            raise HTTPException(status_code=404, detail="Lien introuvable")
        session.delete(link)
        session.commit()
        return {"message": "Utilisateur retiré du groupe"}
