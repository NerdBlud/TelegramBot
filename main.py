import telebot
from telebot import types

BOT_TOKEN = 'BOT_TOKEN_HERE'
bot = telebot.TeleBot(BOT_TOKEN)

@bot.message_handler(commands=['start'])
def send_welcome(message):
    bot.reply_to(message, 
                 "Hello! I'm a basic Telegram bot. 🤖\n\n"
                 "Available commands:\n"
                 "/start - Start the bot\n"
                 "/help - Get help\n"
                 "/about - Learn about this bot")

@bot.message_handler(commands=['help'])
def send_help(message):
    bot.reply_to(message,
                 "Here's how to use me:\n\n"
                 "Just send me any message and I'll echo it back!\n"
                 "Or use one of the commands from /start")

@bot.message_handler(commands=['about'])
def send_about(message):
    bot.reply_to(message,
                 "I'm a simple Telegram bot built with Python.\n"
                 "I can respond to commands and echo your messages!")

@bot.message_handler(func=lambda message: True)
def echo_all(message):
    bot.reply_to(message, f"You said: {message.text}")

if __name__ == '__main__':
    print("Bot is running...")
    bot.infinity_polling()