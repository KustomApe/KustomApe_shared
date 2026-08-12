class Parent:
    def __init__(self):
        self.__secret = "親の値"

    def show(self):
        print(self.__secret)

class Child(Parent):
    def __init__(self):
        super().__init__()
        self.__secret = "子の値"

    def show_child(self):
        print(self.__secret)

c = Child()
c.show()
c.show_child()
print(c.__dict__)
