
from User import User

user_bank = {}

def user_info(ask):
    while True:
        user_input = input(ask).strip()
        if user_input:
            return user_input

def user_dupe(duplicate):
    values = user_bank.values()
    usernames = [user.username for user in values]
    if duplicate in usernames:
        print ("Username already taken, please try again" )
        return True
    return False

def email_dupe(duplicate):
    print(duplicate in user_bank)
    if duplicate in user_bank:
        print("That email is already registered. Please try a different email address.")
        return True
    return False

def get_username():
    while True:
        user_id = user_info("Please Enter A Username Name:  ").lower()
        is_dupe = user_dupe(user_id)
        if not is_dupe:
            return user_id

def get_email():
    while True:
        user_email = user_info("Please Enter A Valid Email Address:  ").lower()
        is_dupe = email_dupe(user_email)
        if not is_dupe:
            return user_email

def get_password():
    while True:
        password = user_info("Please Enter Password:  ")
        confirm = user_info("Please Confirm Password:  ")
        if password == confirm:
            return password
        print("\nPasswords do not match! Try Again\n")

def alpha(string):
    if not string.isalpha():
        print("Alpha Characters Only, Please Try Again")
        return True
    return False

def names(prompt):
    while True:
        name_value = user_info(prompt)
        if not alpha(name_value):
            return name_value



def registration():
    print("\n Please Create An Account\n")
    profile_pic = user_info("Please Upload Avatar:  ")
    favorite_char = user_info("Who is your favorite anime character:  ")
    first_name = names("Please Enter First Name:  ")
    last_name = names("Please Enter Last Name:  ")
    email = get_email()
    username = get_username()
    password = get_password()
    user_register = User(profile_pic, first_name, last_name, username, password, favorite_char, email)
    return user_register

while True:
    new_nerd = registration()
    user_bank[new_nerd.email] = new_nerd
    # registration()
# print(vars(user_bank[new_nerd.email]))


