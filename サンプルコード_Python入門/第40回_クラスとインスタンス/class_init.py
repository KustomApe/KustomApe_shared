class User:
    def __init__(self, name, email):
        self.name = name
        self.email = email


u = User("さとう", "taro@example.com")

print(u.name)
print(u.email)
