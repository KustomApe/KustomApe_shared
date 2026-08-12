class Animal:
    count = 0

class Dog(Animal):
    pass

Dog.count += 1
print(Animal.count, Dog.count)
