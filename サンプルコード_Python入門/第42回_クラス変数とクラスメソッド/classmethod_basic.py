class User:
    count = 0

    def __init__(self, name):
        self.name = name
        User.count += 1

    @classmethod
    def how_many(cls):
        return cls.count

User("さとう")
User("たなか")
print(User.count, User.how_many())
