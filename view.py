from telebot import types
from model import Task

PAGE_SIZE = 5


def tasks_screen(
    tasks: list[Task], current_page: int = 0
) -> tuple[str, types.InlineKeyboardMarkup]:

    markup = types.InlineKeyboardMarkup()
    tasks_buttons = []

    page_start = current_page * PAGE_SIZE
    page_end = (current_page + 1) * PAGE_SIZE
    page_tasks = tasks[page_start:page_end]

    text = "Ваши задачи:\n"
    for i, task in enumerate(page_tasks, start=1):
        text += f"{i + page_start}. {task.name}\n"
        tasks_buttons.append(
            types.InlineKeyboardButton(
                text=str(i + page_start),
                callback_data=f"open_task:{i + page_start}:{current_page}:{task.task_id}",
            )
        )

    text += "\nВведите задачу, чтобы она добавилась в список."

    markup.row(*tasks_buttons)

    page_buttons = []
    if current_page > 0:
        page_buttons.append(
            types.InlineKeyboardButton("⬅️", callback_data=f"tasks:{current_page-1}"),
        )

    if page_end < len(tasks):
        page_buttons.append(
            types.InlineKeyboardButton("➡️", callback_data=f"tasks:{current_page+1}"),
        )

    markup.row(*page_buttons)
    return text, markup


def task_screen(
    task: Task, page: int = 0, number: int = 0
) -> tuple[str, types.InlineKeyboardMarkup]:
    markup = types.InlineKeyboardMarkup()
    buttons = []
    buttons.append(types.InlineKeyboardButton(text="↩️", callback_data=f"tasks:{page}"))
    buttons.append(
        types.InlineKeyboardButton(text="✅", callback_data=f"ready:{task.task_id}")
    )
    markup.row(*buttons)

    text = f"{number}. {task.name}\nДата выполнения: {task.due_date}"

    return text, markup
