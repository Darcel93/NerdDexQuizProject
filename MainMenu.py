
from Menus import Menus
import Registration
import Homepage

menus = Menus()

def application_start():
    while True:
        menus.main_menu()
        choice = input("\nPlease input a selection: \n").strip()
        if choice not in ("1", "2"):
            print("Not a valid selection!")
            continue
        new_user = None
        if choice == "1":
            new_user = Registration.login()
        elif choice == "2":
            new_user = Registration.registration()
        Homepage.profile_menu_select(new_user)



while True:
    application_start()


