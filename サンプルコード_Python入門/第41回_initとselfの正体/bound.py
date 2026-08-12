class Dog:
    def __init__(self, name):
        self.name = name

    def bark(self):
        print(f"{self.name}: ワン")

d = Dog("ポチ")
print(Dog.bark)
print(d.bark)
