from sqlmodel import SQLModel, Field, Relationship
from typing import Optional, TYPE_CHECKING
import datetime

if TYPE_CHECKING:
    from app.models.user import User
    from app.models.group import Group

class Task(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    title: str
    description: Optional[str] = None
    status: str = Field(default="pending")
    deadline: Optional[datetime.datetime] = None

    owner_id: Optional[int] = Field(default=None, foreign_key="user.id")
    group_id: Optional[int] = Field(default=None, foreign_key="group.id")

    owner: "User" = Relationship(back_populates="tasks")
    group: "Group" = Relationship(back_populates="tasks")
