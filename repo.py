from model import Task, User
from operator import attrgetter


class InMemoryTasksRepo:
    def __init__(self):
        self.tasks: dict[int, Task] = {}

    def add(self, task: Task) -> None:
        self.tasks[task.task_id] = task

    def get(self, task_id: int) -> Task | None:
        return self.tasks.get(task_id)

    def get_user_tasks(self, user_id: int) -> list[Task]:
        user_tasks = [
            task for task in self.tasks.values() if task.tg_user_id == user_id
        ]
        return sorted(user_tasks, key=attrgetter("created_at"), reverse=True)

    def get_all(self) -> list[Task]:
        user_tasks = [task for task in self.tasks.values()]
        return sorted(user_tasks, key=attrgetter("created_at"), reverse=True)

    def get_active(self, user_id: int) -> list[Task]:
        return [
            task for task in self.get_user_tasks(user_id=user_id) if not task.is_done
        ]


class InMemoryScreenRepo:
    def __init__(self):
        self.screen: dict[int, str] = {}

    def get_current(self, user_id) -> str | None:
        return self.screen.get(user_id)

    def set_current(self, screen, user_id) -> None:
        self.screen[user_id] = screen


class InMemoryUserRepo:
    def __init__(self):
        self.users: dict[int, User] = {}

    def add(self, user: User) -> None:
        self.users[user.user_id] = user
