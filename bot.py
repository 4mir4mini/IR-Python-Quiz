import os
from dotenv import load_dotenv
from telegram.ext import Application, CommandHandler
from telegram import InlineKeyboardButton, InlineKeyboardMarkup

load_dotenv()

token = os.getenv('token')


commands = [
    ('start', 'Start the bot'),
    ('say', 'Repeat your message')
]

async def start(update, context):
    username = update.effective_user.username
    button = InlineKeyboardButton('Test', callback_data='test_1')
    button2 = InlineKeyboardButton('Test 2', callback_data='test_2')
    keyboard = [[button, button2]]
    markup = InlineKeyboardMarkup(keyboard)

    await update.message.reply_text(f"Salam {username}", reply_markup=markup)


async def say(update, context):
    await update.message.reply_text(' '.join(context.args))


async def setup(app):
    await app.bot.set_my_commands(commands)

app = Application.builder().token(token).post_init(setup).build()

say_command = CommandHandler('say', say)
app.add_handler(say_command)

start_command = CommandHandler('start', start)
app.add_handler(start_command)

app.run_polling()