class Dog:
    species = "イヌ"

    def __init__(self, name):
        self.name = name

a = Dog("ポチ")
b = Dog("ハチ")
print(a.species, b.species, Dog.species)
print(a.name, b.name)
