def gen():
    print("A")
    yield 1
    print("B")
    yield 2
    print("C")

g = gen()
print("生成しただけ")
print(next(g))
print(next(g))

try:
    next(g)
except StopIteration:
    print("終わり")
