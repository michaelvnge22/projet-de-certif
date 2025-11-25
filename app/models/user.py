from sqlmodel import SQLModel, Field, Relationship
from typing import Optional, List, TYPE_CHECKING

import datetime

if TYPE_CHECKING:
    from app.models.group import GroupUserLink
    from app.models.task import Task

class User(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    username: str = Field(index=True, unique=True)
    email: str = Field(index=True, unique=True)
    hashed_password: str
    created_at: datetime.datetime = Field(default_factory=datetime.datetime.utcnow)

    # Relations
    groups: List["GroupUserLink"] = Relationship(back_populates="user")
    tasks: List["Task"] = Relationship(back_populates="owner")
