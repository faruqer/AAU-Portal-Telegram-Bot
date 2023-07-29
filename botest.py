import telebot
import env

bot = telebot.TeleBot(env.API_TOKEN)


@bot.message_handler(commands=["start"])
def start_msg(message):
    first_name = message.from_user.first_name
    welcome_msg = (
        f"👋 {first_name}, Welcome to the Addis Ababa University Portal Bot."
        "\nClick /help to see available commands"
    )
    bot.send_message(message.chat.id, welcome_msg)


@bot.message_handler(commands=["help"])
def help_msg(message):
    text = """
Welcome to the help page! Here are the available commands:
/start - Start the bot
/help - Show available commands
/about - Show information about the program
/see_grades - View your grades
"""
    bot.send_message(message.chat.id, text)


@bot.message_handler(commands=["about"])
def about(message):
    text = "Portal bot for faster access to AAU grade report data."
    bot.send_message(message.chat.id, text)


@bot.message_handler(func=lambda message: True)
def fallback(message):
    bot.reply_to(message, "Sorry, I didn't understand that command. Use /help.")


if __name__ == "__main__":
    bot.polling()
