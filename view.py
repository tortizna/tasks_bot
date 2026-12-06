from telebot import types
from model import Task


def tasks_screen(tasks: list[Task]) -> tuple[str, types.InlineKeyboardMarkup]:
    markup = types.InlineKeyboardMarkup()
    buttons = []

    text = "Ваши задачи:\n"
    for i, task in enumerate(tasks, start=1):
        text += f"{i}. {task.name}\n"
        buttons.append(
            types.InlineKeyboardButton(
                text=str(i), callback_data=f"open_task:{task.task_id}"
            )
        )

    markup.row(*buttons)
    return text, markup


def task_screen(task: Task) -> tuple[str, types.InlineKeyboardMarkup]:
    markup = types.InlineKeyboardMarkup()
    buttons = []
    buttons.append(types.InlineKeyboardButton(text="Назад", callback_data="return"))
    buttons.append(
        types.InlineKeyboardButton(text="Готово", callback_data=f"ready:{task.task_id}")
    )
    markup.row(*buttons)

    text = f"{task.task_id}. {task.name}"

    return text, markup
