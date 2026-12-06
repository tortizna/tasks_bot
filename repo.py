from model import Task


class InMemoryTasksRepo:
    def __init__(self):
        self.tasks: dict[int, Task] = {}

    def add(self, task: Task) -> None:
        self.tasks[task.task_id] = task

    def get(self, task_id: int) -> Task | None:
        return self.tasks.get(task_id)

    def get_all(self) -> list[Task]:
        return list(self.tasks.values())

    def get_active(self) -> list[Task]:
        return [task for task in self.tasks.values() if not task.is_done]


class InMemoryScreenRepo:
    def __init__(self):
        self.screen = None

    def get_current(self) -> str | None:
        return self.screen

    def set_current(self, screen) -> None:
        self.screen = screen
