class User:
    def __init__(self, name, email):
        self.name = name
        self.email = email

    def display(self):
        return f"{self.name} <{self.email}>"


a = User("さとう", "taro@example.com")
b = User("たなか", "hanako@example.com")

print(a.display())
print(b.display())
print(a.name, b.name)
