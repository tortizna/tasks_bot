from datetime import date
from dataclasses import dataclass, field
from datetime import datetime


@dataclass
class Task:
    """ToDo list task model"""

    name: str
    user_id: int
    # TODO figure how to work with autoincrement without None, task_id should persist
    task_id: int | None = None  # = field(default_factory=count(1).__next__, init=False)
    created_at: datetime = field(default_factory=datetime.now, init=False)
    is_done: bool = False
    due_date: date | None = None

    def __str__(self):
        return f"Task: {self.name}"

    def __repr__(self):
        return f"Task: {self.name}"

    def close_task(self):
        if not self.is_done:
            self.is_done = True


@dataclass
class User:
    """User model"""

    user_id: int  # = field(default_factory=count(1).__next__, init=False)
    msg_id: int | None
    tasks: list = field(default_factory=list)

    def add_task(self, task: Task):
        self.tasks.append(task)
