from sqlmodel import SQLModel, Field, Relationship
from typing import Optional, List, TYPE_CHECKING

if TYPE_CHECKING:
    from app.models.user import User
    from app.models.task import Task

class Group(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    name: str = Field(index=True, unique=True)
    description: Optional[str] = None

    members: List["GroupUserLink"] = Relationship(back_populates="group")
    tasks: List["Task"] = Relationship(back_populates="group")

class GroupUserLink(SQLModel, table=True):
    user_id: Optional[int] = Field(default=None, foreign_key="user.id", primary_key=True)
    group_id: Optional[int] = Field(default=None, foreign_key="group.id", primary_key=True)

    user: "User" = Relationship(back_populates="groups")
    group: "Group" = Relationship(back_populates="members")
