class Dog:
    def __init__(self, name):
        self.name = name

    def bark(self):
        print(f"{self.name}: ワン")

    def bark_twice(self):
        self.bark()
        self.bark()

d = Dog("ポチ")
d.bark_twice()
