class User:
    def __init__  (self, profile_pic,first_name, last_name, username, password, favorite_char, top_five_animated=list[str], email=""):
        self.profile_pic = profile_pic
        self.first_name = first_name
        self.last_name = last_name
        self.username = username
        self.password = password
        self.email = email
        self.favorite_char = favorite_char # I would rename this field, char usually means character as in 'a', 'b'
        self.top_five_animated = top_five_animated






