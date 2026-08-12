class Dog:
    species = "イヌ"

    def __init__(self, name):
        self.name = name

a = Dog("ポチ")
b = Dog("ハチ")

a.species = "柴犬"
print(a.species, b.species, Dog.species)
print(a.__dict__)
print(b.__dict__)
