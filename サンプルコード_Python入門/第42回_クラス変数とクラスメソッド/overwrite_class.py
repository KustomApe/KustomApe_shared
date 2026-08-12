class Dog:
    species = "イヌ"

    def __init__(self, name):
        self.name = name

a = Dog("ポチ")
b = Dog("ハチ")

Dog.species = "犬"
print(a.species, b.species)
