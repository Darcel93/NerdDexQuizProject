import Registration
from Menus import Menus
import Questions


menu_profile = Menus()

def user_inputs(prompt):
    while True:
        enter_input = input(prompt).strip()
        if enter_input:
            return enter_input

def profile_menu_select(user):
    while True:
        menu_profile.profile_menu()
        choice = user_inputs("\nchoose your path: \n")
        if choice == "1":
            Questions.questions(user)
        elif choice == "2":
            profile_updates(user)
        elif choice == "3":
            Questions.quiz_scores(user)
        elif choice == "4":
            return
        else:
            print("Not a valid selection")


def profile_updates(user):
    prompts = ["Upload new avatar photo: ", "Please enter new username: ", "Please enter new password: ", "Tell us your story arc: ", "Who is your favorite Anime Character? ",]
    while True:
        menu_profile.profile_edit()
        edits = user_inputs("\nWhat would you like to update? \n")
        if edits == "6":
            print("\n".join(user.top_five_animated))
            new_top_five = Registration.top_shows()
            if not new_top_five:
                print("Your top 5 has been updated!")
            user.top_five_animated = new_top_five
            continue
        input_prompts = prompts[int(edits) -1]
        # if int(edits) < 6
        user_selection = user_inputs(input_prompts)
        if edits == "1":
            user.profile_pic = user_selection
            print("Avatar updated!")
        elif edits == "2":
            user.username = user_selection
            print("Username updated!")
        elif edits == "3":
            user.password = user_selection
            print("Password updated!")
        elif edits == "4":
            user.bio = user_selection
            print("Bio updated!")
        elif edits == "5":
            user.favorite_char = user_selection
            print("Favorite character updated!")

        elif edits == "7":
            return
        else:
            print("Not a valid selection")
#
# def favorite_characters():


# def scoreboard(user):
#     return Questions.quiz_scores(user)








