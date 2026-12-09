import telebot
from model import Task, User
from view import tasks_screen, task_screen
from repo import SQLAlchemyUserRepo, SQLAlchmemyTasksRepo
from settings import TOKEN
from orm import start_mappers, metadata

from sqlalchemy import MetaData, create_engine

engine = create_engine("sqlite:///my.db", echo=True)

tasks_repo = SQLAlchmemyTasksRepo(engine)
user_reop = SQLAlchemyUserRepo(engine)


bot = telebot.TeleBot(TOKEN, parse_mode=None)


def clear_screen(chat_id, user_id) -> None:
    screen_message_id = user_reop.get_msg_id(user_id=user_id)
    if screen_message_id:
        bot.delete_message(chat_id, screen_message_id)


@bot.callback_query_handler(func=lambda call: call.data.startswith("open_task:"))
def query_text(call):
    bot.answer_callback_query(call.id)
    user_id = call.from_user.id
    user = User(user_id, call.message.chat.id)
    task_id = int(call.data.split(":")[-1])
    task = tasks_repo.get(task_id)
    clear_screen(call.message.chat.id, user_id)

    page = int(call.data.split(":")[-2])

    number = int(call.data.split(":")[-3])

    text, markup = task_screen(task, page=page, number=number)

    msg = bot.send_message(call.message.chat.id, text=text, reply_markup=markup)

    user_reop.add_or_update(user_id, msg.message_id)


@bot.callback_query_handler(func=lambda call: call.data.startswith("ready"))
def query_text(call):

    bot.answer_callback_query(call.id)
    user_id = call.from_user.id
    user = User(user_id, call.message.chat.id)

    clear_screen(call.message.chat.id, user_id)

    task = tasks_repo.get(int(call.data.split(":")[-1]))
    task.is_done = True
    text, markup = tasks_screen(tasks_repo.get_active(user_id))

    msg = bot.send_message(call.message.chat.id, text=text, reply_markup=markup)

    user_reop.add_or_update(user_id, msg.message_id)


@bot.callback_query_handler(func=lambda call: call.data.startswith("tasks"))
def query_text(call):

    bot.answer_callback_query(call.id)
    user_id = call.from_user.id
    user = User(user_id, call.message.chat.id)

    clear_screen(call.message.chat.id, user_id)

    page = int(call.data.split(":")[-1])
    text, markup = tasks_screen(tasks_repo.get_active(user_id), page)

    msg = bot.send_message(call.message.chat.id, text=text, reply_markup=markup)

    user_reop.add_or_update(user_id, msg.message_id)


@bot.message_handler(func=lambda m: True)
def echo_all(message):
    user_id = message.from_user.id

    task = Task(name=message.text, user_id=user_id)
    tasks_repo.add(task)

    bot.delete_message(message.chat.id, message.message_id)
    clear_screen(message.chat.id, user_id)

    text, markup = tasks_screen(tasks=tasks_repo.get_active(user_id))
    msg = bot.send_message(message.chat.id, text=text, reply_markup=markup)

    user_reop.add_or_update(user_id, msg.message_id)


start_mappers()
metadata.create_all(engine)

bot.infinity_polling()
