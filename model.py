from datetime import date
from dataclasses import dataclass, field
from itertools import count
from datetime import datetime


@dataclass
class Task:
    """ToDo list task model"""

    name: str
    tg_user_id: int
    task_id: int = field(default_factory=count(1).__next__, init=False)
    created_at: datetime = field(default_factory=datetime.now, init=False)
    user_id: int = field(default_factory=count(1).__next__, init=False)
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
    tasks: list = field(default_factory=list)

    def add_task(self, task: Task):
        self.tasks.append(task)


if __name__ == "__main__":
    task_1 = Task(name="")
    task_2 = Task(name="")

    print(task_1.task_id)
    print(task_2.task_id)
