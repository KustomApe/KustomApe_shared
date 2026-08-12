class User:
    count = 0

    @classmethod
    def how_many(cls):
        return cls.count

u = User()
print(u.how_many())
