from sqlalchemy import (
    BigInteger,
    Boolean,
    Column,
    Date,
    DateTime,
    ForeignKey,
    Integer,
    MetaData,
    String,
    Table,
)
from sqlalchemy.orm import registry, relationship

from model import Task, User

metadata = MetaData()
mapper_registry = registry(metadata=metadata)

users_table = Table(
    "users",
    metadata,
    Column("user_id", Integer, primary_key=True, autoincrement=True),
    Column("msg_id", Integer),
)

tasks_table = Table(
    "tasks",
    metadata,
    Column("task_id", Integer, primary_key=True, autoincrement=True),
    Column("name", String(255), nullable=False),
    Column("created_at", DateTime, nullable=False),
    Column("user_id", ForeignKey("users.user_id"), nullable=False),
    Column("is_done", Boolean, nullable=False, default=False),
    Column("due_date", Date, nullable=True),
)


def start_mappers() -> None:
    mapper_registry.map_imperatively(Task, tasks_table)
    mapper_registry.map_imperatively(
        User,
        users_table,
        properties={
            "tasks": relationship(
                Task,
                cascade="all, delete-orphan",
            ),
        },
    )
