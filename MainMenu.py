
from Menus import Menus
import Registration

menu_main = Menus()

def menu_select(prompt):
    while True:
        menu_main.main_menu()
        choice = input(prompt).strip()
        if choice in ("1", "2"):
            return choice
        print("Not a valid selection!")


def menus_main():
    choice = menu_select("\nPlease input a selection: \n")
    if choice == "1":
        login = Registration.login()
    elif choice == "2":
        new_register = Registration.registration()


while True:
    menus_main()


