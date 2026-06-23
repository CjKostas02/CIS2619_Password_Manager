class User:
    userID = 0
    name = ""
    username = ""
    password = ""

    def __init__(self, userid, name, username, password):
        self.userID = userid
        self.name = name
        self.username = username
        self.password = password

class Login:
    form = ""
    fields = ""

    def validateOnSubmit(self):
        print("validateOnSubmit")

    def __init__(self, form, fields):
        self.form = form
        self.fields = fields
        self.validateOnSubmit()

class Password:
    userID = 0
    passwordID = 0
    website = ""
    username = ""
    password = ""

    def __init__(self, userID, passwordID, website, username, password):
        self.userID = userID
        self.passwordID = passwordID
        self.website = website
        self.username = username
        self.password = password

    def showUsername(self):
        print("hideUsername")

    def hideUsername(self):
        print("hideUsername")

    def showPassword(self):
        print("showPassword")

    def hidePassword(self):
        print("hidePassword")

    def updateUsername(self, username):
        print("updateUsername")

    def updatePassword(self, password):
        print("updatePassword")


def test():
    print("test")
    return 1



print(test())