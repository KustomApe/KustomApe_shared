class Dog:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def introduce(self):
        return f"{self.name}（{self.age}歳）です"

    def speak(self):
        return "ワン"


class Cat:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def introduce(self):
        return f"{self.name}（{self.age}歳）です"

    def speak(self):
        return "ニャー"


dog = Dog("ポチ", 3)
cat = Cat("タマ", 5)

print(dog.introduce())
print(dog.speak())
print(cat.introduce())
print(cat.speak())
