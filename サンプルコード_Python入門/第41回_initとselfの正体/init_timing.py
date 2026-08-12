class User:
    def __init__(self, name, email):
        print("__init__ が呼ばれました")
        self.name = name
        self.email = email

u = User("さとう", "taro@example.com")
print(u.name)
