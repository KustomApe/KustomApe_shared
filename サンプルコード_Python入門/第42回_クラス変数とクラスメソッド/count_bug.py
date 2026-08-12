class User:
    count = 0

    def __init__(self, name):
        self.name = name
        self.count += 1

User("さとう")
User("たなか")
print(User.count)
