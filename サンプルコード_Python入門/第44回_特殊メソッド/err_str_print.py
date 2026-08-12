class Bad:
    def __str__(self):
        print(f"値は{self.__class__.__name__}です")

print(Bad())
