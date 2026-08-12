class Animal:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def introduce(self):
        return f"{self.name}（{self.age}歳）です"


class Dog(Animal):
    def speak(self):
        return "ワン"

    def fetch(self, item):
        return f"{self.name}は{item}を取ってきた"


class Cat(Animal):
    def speak(self):
        return "ニャー"


dog = Dog("ポチ", 3)
print(dog.fetch("ボール"))
