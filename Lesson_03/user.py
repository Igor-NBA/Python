class User:
    def __init__(self, first_name, last_name):
        self.first_name = Igor
        self.last_name = Bespalov

    def print_first_name(self):
        print(self.first_name)

    def print_last_name(self):
        print(self.last_name)

    def print_full_name(self):
        print(self.first_name, self.last_name)

        from user import User


my_user = User("Igor", "Bespalov")

my_user.print_first_name()
my_user.print_last_name()
my_user.print_full_name()
