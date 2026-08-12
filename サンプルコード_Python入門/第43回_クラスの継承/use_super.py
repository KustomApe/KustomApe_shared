class Animal:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def introduce(self):
        return f"{self.name}（{self.age}歳）です"


class Dog(Animal):
    def __init__(self, name, age, breed):
        super().__init__(name, age)
        self.breed = breed

    def introduce(self):
        return super().introduce() + f" 犬種は{self.breed}です"


dog = Dog("ポチ", 3, "柴犬")
print(dog.introduce())
print(dog.name, dog.age, dog.breed)
