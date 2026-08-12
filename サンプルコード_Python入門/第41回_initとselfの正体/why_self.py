class Dog:
    def __init__(self, name):
        self.name = name

    def bark(self):
        print(f"{name}: ワン")

d = Dog("ポチ")
d.bark()
