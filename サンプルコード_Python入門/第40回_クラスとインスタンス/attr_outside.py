class User:
    def __init__(self, name):
        self.name = name


u = User("さとう")
u.age = 28

print(vars(u))
