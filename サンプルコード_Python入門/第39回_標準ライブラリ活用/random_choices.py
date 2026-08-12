import random

random.seed(1)

print(random.choices(["当", "外"], weights=[1, 9], k=5))
