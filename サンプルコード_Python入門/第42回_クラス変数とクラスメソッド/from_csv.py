class User:
    count = 0

    def __init__(self, name):
        self.name = name
        User.count += 1

    @classmethod
    def from_csv(cls, line):
        name, email = line.split(",")
        u = cls(name)
        u.email = email
        return u

u = User.from_csv("さとう,taro@example.com")
print(u.name, u.email)
