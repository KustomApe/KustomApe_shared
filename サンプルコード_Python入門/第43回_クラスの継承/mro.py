class Walkable:
    def move(self):
        return "歩く"


class Swimmable:
    def move(self):
        return "泳ぐ"


class Duck(Walkable, Swimmable):
    pass


duck = Duck()
print(duck.move())
print([cls.__name__ for cls in Duck.__mro__])
