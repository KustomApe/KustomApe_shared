class User:
    count = 0

    def how_many(cls):
        return cls.count

print(User.how_many())
