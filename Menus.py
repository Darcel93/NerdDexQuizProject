# So far phenomenal
# This is perfect use of single responsibility
# The sole purpose of this class is to display menus and that is what you are doing perfectly
# 1000 / 100, great job :)
class Menus:
    def main_menu(self):
        print("\nMain Menu\n")
        print("1. Login")
        print("2. Register")

    def profile_menu(self):
        print(f"\nWelcome back Nerd!")
        print("1. Take a Quiz?")
        print("2. Edit Profile")
        print("3. View Leaderboard")
        print("4. Logout")


    def profile_edit(self):
        print("1. Change Avatar")
        print("2. Change User Name")
        print("3. Change Password")
        print("4. Update Bio")
        print("5. Return to previous menu")