class Animal:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def introduce(self):
        return f"{self.name}（{self.age}歳）です"


class Dog(Animal):
    def introduce(self):
        return f"わたしは犬の{self.name}、{self.age}歳です"


animal = Animal("なにか", 1)
dog = Dog("ポチ", 3)

print(animal.introduce())
print(dog.introduce())
