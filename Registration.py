
from User import User
import Homepage

# I would move this to another class
# reason, separates responsibility
user_bank = {}

# This function is exactly the same as user_inputs in the Homepage.py
# # See Homepage.py:10
def user_info(ask):
    while True:
        user_input = input(ask).strip()
        if user_input:
            return user_input


def user_dupe(duplicate):
    # Rename the argument to something different
    # duplicate makes it seem that there's already a duplicate
    # could cause confusion
    values = user_bank.values()
    usernames = [user.username for user in values]
    if duplicate in usernames:
        # The error message is good but makes it that this function is no longer reusable
        print ("Username already taken, please try again" )
        return True
    return False

def email_dupe(duplicate):
    # Rename the argument to something different
    # duplicate makes it seem that there's already a duplicate
    # could cause confusion
    if duplicate in user_bank:
        # The error message is good but makes it that this function is no longer reusable
        print("That email is already registered. Please try a different email address.")
        return True
    return False

def get_username():
    # This function can be reworked to use later for example Login
    while True:
        user_id = user_info("Please Enter A Username Name:  ").lower()
        # Please Enter A Username Name -- HAHA I missed this. I still make mistakes like these
        is_dupe = user_dupe(user_id)
        if not is_dupe:
            return user_id

def get_email():
    # This can be reused as well if cleaned up
    while True:
        user_email = user_info("Please Enter A Valid Email Address:  ").lower()
        is_dupe = email_dupe(user_email)
        if not is_dupe:
            return user_email

def get_password():
    # This is fine
    while True:
        password = user_info("Please Enter Password:  ")
        confirm = user_info("Please Confirm Password:  ")
        if password == confirm:
            return password
        print("\nPasswords do not match! Try Again\n")

def alpha(string):
    # This is fine because I made you write it. Haha
    if not string.isalpha():
        print("Alpha Characters Only, Please Try Again")
        return True
    return False

# Rename this function, it can be used for something else other than names
def names(prompt):
    while True:
        name_value = user_info(prompt)
        if not alpha(name_value):
            return name_value



def top_shows():
    # Good solution, I like it
    show_list = []
    print("Add an animated show (up to 5), press Enter when done or to skip")
    while len(show_list) < 5:
        top_five = input(f"{len(show_list) + 1}. ").strip() # Could have used user_info function here
        if top_five == "":
            break
        show_list.append(top_five)
    return show_list



def registration():
    # Great function here, good job :)
    print("\n Please Create An Account\n")
    profile_pic = user_info("Please Upload Avatar:  ")
    top_five_animated = top_shows()
    favorite_char = user_info("Who is your favorite anime character:  ")
    first_name = names("Please Enter First Name:  ")
    last_name = names("Please Enter Last Name:  ")
    email = get_email()
    username = get_username()
    password = get_password()
    new_nerd = User(profile_pic, first_name, last_name, username, password, favorite_char, top_five_animated, email)
    user_bank[new_nerd.email] = new_nerd
    return new_nerd

# This function needs reworking
# You've created an interconnected dependency on another function, homepage
# No need to return homepage here at all
# It breaks menus_main in MainMenu.py:21
def login():
    while True:
        login_name = user_info("Please Enter your Username: ")
        login_password = user_info("Please Enter your Password: ")
        for user in user_bank.values():
            if login_name == user.username and login_password == user.password:
                print("Access Granted!")
                home = Homepage.profile_menu_select()
                return home
        print("Username or Password is Incorrect")











