import random

random.seed(1)

print(random.randint(1, 10))
print(random.choice(["A", "B", "C"]))

items = [1, 2, 3, 4, 5]
random.shuffle(items)
print(items)

print(random.sample([1, 2, 3, 4, 5], 3))
print(round(random.random(), 4))
