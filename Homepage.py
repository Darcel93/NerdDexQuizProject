import Registration
from Menus import Menus
import Questions


menu_profile = Menus()

def user_updates(prompt):
    while True:
        update = input(prompt).strip()
        if update:
            return update

def profile_menu_select(user):
    while True:
        menu_profile.profile_menu()
        choice = input("\nchoose your path: \n").strip()
        if choice == "1":
            Questions.questions(user)
        elif choice == "2":
            homepage = profile_updates(user)
            return homepage
        elif choice == "3":
            scoreboard(user)
        elif choice == "4":
            back =  menu_profile.main_menu()
            return back
        else:
            print("Not a valid selection")


def profile_updates(user):
    while True:
        menu_profile.profile_edit()
        edits = user_updates("\nWhat would you like to update? \n").strip()
        if edits == "1":
            avatar = user_updates("Upload new avatar photo: ")
            user.profile_pic = avatar
            print("Avatar updated!")
        elif edits == "2":
            new_username = user_updates("Please enter new username: ")
            user.username = new_username
            print("Username updated!")
        elif edits == "3":
            new_password = user_updates("Please enter new password: ")
            user.password = new_password
            print("Password updated!")
        elif edits == "4":
            bio = user_updates("Tell us your story arc: ")
            user.bio = bio
            print("Bio updated!")
            # print(bio)
        elif edits == "5":
            new_character = user_updates("Who is your favorite Anime Character? ")
            user.favorite_char = new_character
            print("Favorite character updated!")
        elif edits == "6":
            print("\nYour Fave 5: \n")
            print("\n".join(user.top_five_animated))
            new_top_five = Registration.top_shows()
            if not new_top_five:
                print("Your top 5 has been updated!")
            user.top_five_animated = new_top_five

        elif edits == "7":
            return profile_menu_select(user)
        else:
            print("Not a valid selection")


def scoreboard(user):
    return Questions.quiz_scores(user)







