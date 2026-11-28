import os
import telebot

TOKEN = os.getenv("BOT_TOKEN")
bot = telebot.TeleBot(TOKEN)

@bot.message_handler(commands=['start'])
def start(message):
    bot.reply_to(
        message,
        "سلام! به ربات تحلیل طلای ۱۷ عیار خوش آمدید. 🪙"
    )

bot.infinity_polling()
