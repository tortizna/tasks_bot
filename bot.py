import telebot
from model import Task
from view import tasks_screen, task_screen

TOKEN = ""
tasks: dict[int, Task] = dict()
screen_message_id = None

bot = telebot.TeleBot(TOKEN, parse_mode=None)


def clear_screen(chat_id) -> None:
    if screen_message_id is None:
        return
    bot.delete_message(chat_id, screen_message_id)


@bot.callback_query_handler(func=lambda call: call.data.startswith("open_task:"))
def query_text(call):
    global screen_message_id

    bot.answer_callback_query(call.id)
    task_id = int(call.data.split(":")[-1])
    task = tasks[task_id]
    clear_screen(call.message.chat.id)

    text, markup = task_screen(task)

    msg = bot.send_message(call.message.chat.id, text=text, reply_markup=markup)
    screen_message_id = msg.message_id


@bot.callback_query_handler(func=lambda call: call.data.startswith("return"))
def query_text(call):
    global screen_message_id

    bot.answer_callback_query(call.id)
    clear_screen(call.message.chat.id)

    text, markup = tasks_screen(tasks.values())

    msg = bot.send_message(call.message.chat.id, text=text, reply_markup=markup)
    screen_message_id = msg.message_id


@bot.callback_query_handler(func=lambda call: call.data.startswith("ready"))
def query_text(call):
    global screen_message_id

    bot.answer_callback_query(call.id)
    clear_screen(call.message.chat.id)

    task = tasks[int(call.data.split(":")[-1])]
    task.is_done = True
    text, markup = tasks_screen(tasks.values())

    msg = bot.send_message(call.message.chat.id, text=text, reply_markup=markup)
    screen_message_id = msg.message_id


@bot.message_handler(func=lambda m: True)
def echo_all(message):
    global screen_message_id

    task = Task(name=message.text)
    tasks[task.task_id] = task

    bot.delete_message(message.chat.id, message.message_id)
    clear_screen(message.chat.id)
    text, markup = tasks_screen(tasks=tasks.values())
    msg = bot.send_message(message.chat.id, text=text, reply_markup=markup)
    screen_message_id = msg.message_id


bot.infinity_polling()
