import telebot
from portal import main
from format_res import *
import env


bot = telebot.TeleBot(env.API_TOKEN)

@bot.message_handler(commands=["start"])
def start_msg(message):
    first_name = message.from_user.first_name
    wellcome_msg = f"👋 {first_name}, Welcome to the Addis Ababa University Portal Bot.\n Click _help_ to see avaliable commands\n /help"
    bot.send_message(message.chat.id, wellcome_msg, parse_mode="Markdown")

@bot.message_handler(commands=["help"])
def register(message):
    help_msg = """
    Welcome to the help page! Here are the available commands:
    /register - Register for an account.
    /subscribe - Subscribe to *premium* service.
    /help - Show available commands.
    /start - Start the program.
    /see_grades - View your grades.
    /about - Show information about the program.
    """
    bot.send_message(message.chat.id, help_msg)

@bot.message_handler(commands=["register"])
def register(message):
    register_msg = "This command allows you to create a new account in the system. It is currently under *development* and will be available soon. Stay tuned for updates!"
    bot.send_message(message.chat.id, register_msg, parse_mode="Markdown")

@bot.message_handler(commands=["subscribe"])
def subscribe(message):
    subcribe_msg = "With this command, you can subscribe to premium service or feature provided by the program. However, please note that the subscription functionality is still under *development* and will be implemented in the near future. We appreciate your patience and apologize for any inconvenience caused."
    bot.send_message(message.chat.id, subcribe_msg, parse_mode="Markdown")

@bot.message_handler(commands=["about"])
def about(message):
    about_msg = """
    This program is developed by @Loading👿_the👿_evil👿_mode👿. 
    The purpose of this program is to overcome the connection problems of our portal😤😫, 
    which are often frustrating and inefficient. To speak truthfully it is so dump and stupidies website I have ever seen.
    
    If you have any questions or suggestions regarding the program, 
    feel free to reach out to me at @Loading👿_the👿_evil👿_mode👿.
    
    We are continuously working on improving and adding new functionalities to the program. 
    Thank you for your understanding and patience as we develop these features.
    """    
    bot.send_message(message.chat.id, about_msg)

@bot.message_handler(commands=["see_grades"])
def see_grades(message):
    ask_id_msg = "Please Send Me Your ID Number"
    bot.send_message(message.chat.id, ask_id_msg)
    bot.register_next_step_handler(message, check_id)

def check_id(message):
    ID = (message.text).split("/")
    if len(ID) == 3 and str(ID[0]).isalpha() and str(ID[1]).isnumeric() and str(ID[2]).isnumeric() and len(ID[0]) == 3 and len(ID[1]) == 4 and len(ID[2]) == 2:
        ask_id_password = "Please Send Me Your Password"
        bot.send_message(message.chat.id, ask_id_password)
        bot.register_next_step_handler(message, check_password, ID)
    else:
        bot.send_message(message.chat.id, "Invalid ID Number")
        ask_id_msg = "Please send me your ID number as it on your ID CARD"
        bot.send_message(message.chat.id, ask_id_msg)
        bot.register_next_step_handler(message, check_id)

def check_password(message, ID):
    PASSWORD = message.text
    if PASSWORD:
        get_grades(ID, PASSWORD, message)
    else:
        bot.send_message(message.chat.id, "Invalid Password")
        bot.register_next_step_handler(message, check_password, ID)
        #TODO: what will happen if it is invalid?

def get_grades(ID, PASSWORD, message):
    # user_tg_id = message.from_user.id
    # first_name = message.from_user.first_name
    # last_name = message.from_user.last_name
    # user_name = message.from_user.user_name
    # is_premium = message.from_user.is_premium
    ID = "/".join(ID)
    tables = main(ID, PASSWORD)
    if tables == False:
        bot.send_message(message.chat. id, "Incorrect Password!!!")
        bot.send_message(message.chat. id, "Use /see_grades command to re-try")
    ava_semesters = find_semisters(tables)
    semester_conv = """ 
            \t1. 1st Year, 1st Semester
            2. 1st Year, 2nd Semester
            3. 2nd Year, 1st Semester
            4. 2nd Year, 2nd Semester
            5. 3rd Year, 1st Semester
            6. 3rd Year, 2nd Semester
            7. 4th Year, 1st Semester
            8. 4th Year, 2nd Semester
            9. 5th Year, 1st Semester
            10. 5th Year, 2nd Semester
            11. 6th Year, 1st Semester
            12. 6th Year, 2nd Semester
        """
    bot.send_message(message.chat.id, semester_conv)
    bot.send_message(message.chat.id, "Which semester do you want?")
    bot.register_next_step_handler(message, choose_semester, ava_semesters, tables)

def choose_semester(message, ava_semesters, tables):
    semester = message.text    
    if semester in ava_semesters:
        formater(tables)
        bot.send_message(message.chat.id, create_table(semester), parse_mode="Markdown")

    else:
        bot.send_message(message.chat.id, "Unavaliable semester for you!!!")
        bot.send_message(message.chat.id, f"please choose from \n{ava_semesters}")
        bot.register_next_step_handler(message, choose_semester, ava_semesters, tables)

@bot.message_handler(func=lambda message: True)
def fallback(message):
    bot.reply_to(message, f"Sorry, I didn't understand that command.\n Click /help to see currently avaliable command.")

while True:
    try:
        bot.polling()
    except Exception:
        pass
