from model import Task, User
from operator import attrgetter

from sqlalchemy import insert, select
from sqlalchemy.orm import sessionmaker


class InMemoryTasksRepo:
    def __init__(self):
        self.tasks: dict[int, Task] = {}

    def add(self, task: Task) -> None:
        self.tasks[task.task_id] = task

    def get(self, task_id: int) -> Task | None:
        return self.tasks.get(task_id)

    def get_user_tasks(self, user_id: int) -> list[Task]:
        user_tasks = [task for task in self.tasks.values() if task.user_id == user_id]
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


class SQLAlchemyRepo:
    def __init__(self, engine):
        self.session = sessionmaker(engine)()


class SQLAlchmemyTasksRepo(SQLAlchemyRepo):
    def add(self, task: Task):
        self.session.add(task)
        self.session.commit()

    def get(self, task_id) -> Task:
        stmt = select(Task).where(Task.task_id == task_id)
        return self.session.scalar(stmt)

    def get_user_tasks(self, user_id: int) -> list[Task]:
        stmt = select(Task).where(Task.user_id == user_id).order_by(Task.created_at.desc())
        return list(self.session.scalars(stmt).all())

    def get_active(self, user_id: int) -> list[Task]:
        stmt = select(Task).where(Task.user_id == user_id, Task.is_done.is_(False)).order_by(Task.created_at.desc())
        return list(self.session.scalars(stmt).all())

    def get_all(self) -> list[Task]:
        return list(self.session.scalars(select(Task).order_by(Task.created_at).desc()).all())


class SQLAlchemyUserRepo(SQLAlchemyRepo):
    def add_or_update(self, user_id: int, msg_id: int) -> None:
        user = self.session.get(User, user_id)
        if user is None:
            user = User(user_id, msg_id)
            self.session.add(user)
        else:
            user.msg_id = msg_id
        self.session.commit()

    def get_msg_id(self, user_id) -> int | None:
        user = self.session.get(User, user_id)
        return user.msg_id if user is not None else None
