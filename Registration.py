

from User import User

user_bank = {}

def user_info(ask):
    while True:
        user_input = input(ask).strip()
        if user_input:
            return user_input

def user_dupe(duplicate):
    for user in user_bank.values():
        if user.username == duplicate:
            print ("Username already taken, please try again" )
            return True
    return False

def email_dupe(duplicate):
        for address in user_bank.values():
            if address.email == duplicate:
                print("That email is already registered. Please try a different email address.")
                return True
        return False

def get_username():
    while True:
        user_id = user_info("Please Enter A Username Name:  ").lower()
        if user_id != user_dupe(user_id):
            return user_id

def get_email():
    while True:
        user_email = user_info("Please Enter A Username Name:  ").lower()
        if user_email != email_dupe(user_email):
            return user_email

def get_password():
    while True:
        password = user_info("Please Enter Password:  ")
        confirm = user_info("Please Confirm Password:  ")
        if password == confirm:
            return password
        print("\nPasswords do not match! Try Again\n")


def registration():
    print("\n Please Create An Account\n")
    profile_pic = user_info("Please Upload Avatar:  ")
    favorite_char = user_info("Who is your favorite anime character:  ")
    first_name = user_info("Please Enter First Name:  ").isalpha()
    last_name = user_info("Please Enter Last Name:  ").isalpha()
    email = get_email()
    username = get_username()
    password = get_password()

    user_register = User(profile_pic, first_name, last_name, username, password, favorite_char, email)
    return user_register

new_nerd = registration()
user_bank[new_nerd.email] = new_nerd
# print(vars(user_bank[new_nerd.email]))

