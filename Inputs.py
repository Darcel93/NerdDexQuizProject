from Homepage import user_inputs


class Inputs:
    @staticmethod
    def user_inputs(prompt):
        while True:
            enter_input = input(prompt).strip()
            if enter_input:
                return enter_input

    @staticmethod
    def get_username_input():
            return user_inputs("Please Enter A Username Name:  ")


    @staticmethod
    def get_password_input():
            return user_inputs("Please Enter Password:  ")


    @staticmethod
    def get_email_input():
            return user_inputs("Please Enter A Valid Email Address:  ")


    @staticmethod
    def first_name_input():
           return user_inputs("Please Enter First Name:  ")

    @staticmethod
    def last_name_input():
        return user_inputs("Please Enter Last Name:  ")