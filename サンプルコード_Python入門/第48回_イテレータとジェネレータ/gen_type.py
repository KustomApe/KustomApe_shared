g = countdown(3)
print(type(g))
print(next(g), next(g), next(g))

try:
    next(g)
except StopIteration:
    print("StopIteration")
