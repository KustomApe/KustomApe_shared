class Money:
    def __init__(self, yen):
        self.yen = yen

    def __add__(self, other):
        if isinstance(other, Money):
            return Money(self.yen + other.yen)
        if isinstance(other, int):
            return Money(self.yen + other)
        return NotImplemented

    def __str__(self):
        return f"{self.yen:,}円"

print(Money(1000) + 100)
