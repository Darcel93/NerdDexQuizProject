from Inputs import Inputs
from User import User
from Menus import Menus
main_menu = Menus()
user_bank = {}



def user_dupe(duplicate):
    values = user_bank.values()
    usernames = [user.username for user in values]
    if duplicate in usernames:
        print ("Username already taken, please try again" )
        return True
    return False

def email_dupe(duplicate):
    if duplicate in user_bank:
        print("That email is already registered. Please try a different email address.")
        return True
    return False

def get_username():
    while True:
        user_id = Inputs.get_username_input()
        is_dupe = user_dupe(user_id)
        if not is_dupe:
            return user_id

def get_email():
    while True:
        user_email = Inputs.get_email_input()
        is_dupe = email_dupe(user_email)
        if not is_dupe:
            return user_email

def get_password():
    while True:
        password = Inputs.get_password_input()
        confirm = Inputs.user_inputs("Please Confirm Password:  ")
        if password == confirm:
            return password
        print("\nPasswords do not match! Try Again\n")

def alpha(string):
    if not string.isalpha():
        print("Alpha Characters Only, Please Try Again")
        return True
    return False

def first_names():
    while True:
        firstname = Inputs.first_name_input()
        if not alpha(firstname):
            return firstname

def last_names():
    while True:
        lastname = Inputs.last_name_input()
        if not alpha(lastname):
            return lastname


def top_shows():
    show_list = []
    print("Add an animated show (up to 5), press Enter when done or to skip")
    while len(show_list) < 5:
        top_five = input(f"{len(show_list) + 1}. ").strip()
        if top_five == "":
            break
        show_list.append(top_five)
    return show_list


def registration():
    print("\n Please Create An Account\n")
    profile_pic = Inputs.user_inputs("Please Upload Avatar:  ")
    top_five_animated = top_shows()
    favorite_char = Inputs.user_inputs("Who is your favorite anime character:  ")
    first_name = Inputs.get_username_input()
    last_name = Inputs.last_name_input()
    email = get_email()
    username = get_username()
    password = get_password()
    new_nerd = User(profile_pic, first_name, last_name, username, password, favorite_char, top_five_animated, email)
    user_bank[new_nerd.email] = new_nerd
    return new_nerd


def login():
    while True:
        login_name = Inputs.get_username_input()
        login_password = Inputs.get_password_input()
        for user in user_bank.values():
            if login_name == user.username and login_password == user.password:
                print("Access Granted!")
                return user
        print("Username or Password is Incorrect")
        return None









