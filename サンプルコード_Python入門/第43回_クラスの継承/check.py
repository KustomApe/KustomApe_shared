class Animal:
    pass


class Dog(Animal):
    pass


dog = Dog()

print(isinstance(dog, Dog))
print(isinstance(dog, Animal))
print(isinstance(dog, str))

print(issubclass(Dog, Animal))
print(issubclass(Animal, Dog))

print(type(dog) is Dog)
print(type(dog) is Animal)
