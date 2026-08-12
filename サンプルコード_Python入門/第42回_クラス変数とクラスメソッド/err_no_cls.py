class User:
    count = 0

    @classmethod
    def how_many():
        return User.count

User.how_many()
