import telebot
import env

bot = telebot.TeleBot(env.API_TOKEN)


@bot.message_handler(commands=["start"])
def start_msg(message):
    bot.send_message(message.chat.id, "Welcome to AAU Portal Bot. Use /help")


@bot.message_handler(commands=["help"])
def help_msg(message):
    bot.send_message(message.chat.id, "/start /help /about")


@bot.message_handler(commands=["about"])
def about(message):
    bot.send_message(message.chat.id, "Early scaffold version.")


@bot.message_handler(func=lambda message: True)
def fallback(message):
    bot.reply_to(message, "Unknown command. Use /help")


if __name__ == "__main__":
    bot.polling()
