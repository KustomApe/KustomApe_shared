class Money:
    def __init__(self, yen):
        self.yen = yen

    def __add__(self, other):
        return Money(self.yen + other.yen)

    def __str__(self):
        return f"{self.yen:,}円"

    def __repr__(self):
        return f"Money({self.yen})"

a = Money(1000)
b = Money(500)
print(a + b)
print(repr(a + b))
