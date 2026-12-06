import telebot
from model import Task
from view import tasks_screen, task_screen
from repo import InMemoryScreenRepo, InMemoryTasksRepo
from settings import TOKEN

tasks_repo = InMemoryTasksRepo()
screen_repo = InMemoryScreenRepo()


bot = telebot.TeleBot(TOKEN, parse_mode=None)


def clear_screen(chat_id) -> None:
    screen_message_id = screen_repo.get_current()
    if screen_message_id:
        bot.delete_message(chat_id, screen_message_id)


@bot.callback_query_handler(func=lambda call: call.data.startswith("open_task:"))
def query_text(call):
    bot.answer_callback_query(call.id)
    task_id = int(call.data.split(":")[-1])
    task = tasks_repo.get(task_id)
    clear_screen(call.message.chat.id)

    page = int(call.data.split(":")[-2])

    text, markup = task_screen(task, page=page)

    msg = bot.send_message(call.message.chat.id, text=text, reply_markup=markup)
    screen_repo.set_current(msg.message_id)


@bot.callback_query_handler(func=lambda call: call.data.startswith("ready"))
def query_text(call):

    bot.answer_callback_query(call.id)
    clear_screen(call.message.chat.id)

    task = tasks_repo.get(int(call.data.split(":")[-1]))
    task.is_done = True
    text, markup = tasks_screen(tasks_repo.get_active())

    msg = bot.send_message(call.message.chat.id, text=text, reply_markup=markup)
    screen_repo.set_current(msg.message_id)


@bot.callback_query_handler(func=lambda call: call.data.startswith("tasks"))
def query_text(call):

    bot.answer_callback_query(call.id)
    clear_screen(call.message.chat.id)

    page = int(call.data.split(":")[-1])
    text, markup = tasks_screen(tasks_repo.get_active(), page)

    msg = bot.send_message(call.message.chat.id, text=text, reply_markup=markup)
    screen_repo.set_current(msg.message_id)


@bot.message_handler(func=lambda m: True)
def echo_all(message):
    task = Task(name=message.text)
    tasks_repo.add(task)

    bot.delete_message(message.chat.id, message.message_id)
    clear_screen(message.chat.id)
    text, markup = tasks_screen(tasks=tasks_repo.get_active())
    msg = bot.send_message(message.chat.id, text=text, reply_markup=markup)
    screen_repo.set_current(msg.message_id)


bot.infinity_polling()
