from enum import Enum
from sqlalchemy import ForeignKey
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.database import Base

class Role(Enum):
    CHILD = "child"
    PARENT = "parent"
    TEACHER = "teacher"
    ADMIN = "admin"

class ChildrenParentsModel(Base):
    __tablename__ = "children_parents"

    child_id: Mapped[int] = mapped_column(
        ForeignKey("users.id"),
        primary_key=True
    )
    parent_id: Mapped[int] = mapped_column(
        ForeignKey("users.id"),
        primary_key=True
    )

class UsersModel(Base):
    __tablename__ = 'users'

    id: Mapped[int] = mapped_column(primary_key=True)
    role: Mapped[Role]
    login: Mapped[str] = mapped_column(unique=True)
    email: Mapped[str | None] = mapped_column(unique=True)
    password_hash: Mapped[str]
    first_name: Mapped[str]
    last_name: Mapped[str]
    patronym: Mapped[str | None]

    children: Mapped[list["UsersModel"]] = relationship(
        secondary="children_parents",
        primaryjoin="UsersModel.id == children_parents.c.parent_id",
        secondaryjoin="UsersModel.id == children_parents.c.child_id",
        back_populates="parents",
    )

    parents: Mapped[list["UsersModel"]] = relationship(
        secondary="children_parents",
        primaryjoin="UsersModel.id == children_parents.c.child_id",
        secondaryjoin="UsersModel.id == children_parents.c.parent_id",
        back_populates="children",
    )