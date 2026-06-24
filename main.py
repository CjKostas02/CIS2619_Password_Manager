from operator import truediv


class User:
    userID = 0
    name = ""
    username = ""
    password = ""

    # Constructor
    def __init__(self, userid, name, username, password):
        self.userID = userid
        self.name = name
        self.username = username
        self.password = password

class Login:
    form = ""
    fields = ""

    # Constructor
    def __init__(self, form, fields):
        self.form = form
        self.fields = fields
        self.validateOnSubmit()

    def validateOnSubmit(self):
        print("validateOnSubmit")

    def validateFields(self, field):
        characters = "~`!@#$%^&*()_-+={[}]|\\:;\"\'<,>.?/"
        numbers = "0123456789"

        # validate password length
        validLength = False

        if len(field) >= 8:
            validLength = True

        # check for characters in the password
        hasCharacters = False

        for character in characters:
            if character in field:
                hasCharacters = True

        # check for numbers in the password
        hasNumbers = False

        for number in numbers:
            if number in field:
                hasNumbers = True


        if validLength and hasCharacters and hasNumbers:
            return True

        else:
            return False


    def hashPassword(self, password):
        hash = ""

        return hash


class Password:
    userID = 0
    passwordID = 0
    website = ""
    username = ""
    password = ""

    # Constructor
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

    def addPassword(self, website, username, password):
        print("addPassword")

    def removePassword(self, passwordID):
        print("removePassword")

