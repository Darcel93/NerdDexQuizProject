from Menus import Menus
import Questions


menu_profile = Menus()

def user_updates(prompt):
    while True:
        update = input(prompt).strip()
        if update:
            return update

def profile_menu_select():
    while True:
        menu_profile.profile_menu()
        choice = input("\nchoose your path: \n").strip()
        if choice == "1":
            return Questions.questions()
        elif choice == "2":
            homepage = profile_updates()
            return homepage
        elif choice == "3":
            print("Under construcdtion. Please come back later")
        elif choice == "4":
            back =  menu_profile.main_menu()
            return back
        else:
            print("Not a valid selection")


def profile_updates():
    while True:
        menu_profile.profile_edit()
        edits = user_updates("\nWhat would you like to update? \n").strip()
        if edits == "1":
            avatar = user_updates("Upload new avatar photo: ")
            print("Avatar updated!")
        elif edits == "2":
            new_username = user_updates("Please enter new username: ")
            print("Username updated!")
        elif edits == "3":
            new_password = user_updates("Please enter new password: ")
            print("Password updated!")
        elif edits == "4":
            bio = user_updates("Tell us your story arc: ")
            print("Bio updated!")
        elif edits == "5":
            return profile_menu_select()
        else:
            print("Not a valid selection")



