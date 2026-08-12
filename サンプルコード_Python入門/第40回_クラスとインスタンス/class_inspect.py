class User:
    def __init__(self, name, email):
        self.name = name
        self.email = email

    def display(self):
        return f"{self.name} <{self.email}>"


u = User("さとう", "taro@example.com")

print(vars(u))
print([n for n in dir(u) if not n.startswith("_")])
