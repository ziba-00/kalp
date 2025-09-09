class UserProfile:
    def __init__(self, username, email, password):
        self.__username = username
        self.__email = email
        self.__password = password

    @property
    def username(self):
        return self.__username

    @property
    def email(self):
        return self.__email

    @property
    def password(self):
        return self.__password

    @password.setter
    def password(self, password):
        if len(password) < 8:
            print("Password must be at least 8 characters long")
        else:
            self.__password = password
            print("Password set")

john = UserProfile("john", "john@gmail.com", "090807")
john.password = "123456789"
print(john.password)
print(john.username)
print(john.email)


