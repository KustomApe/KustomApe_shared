def with_return():
    yield 1
    return "終了"
    yield 2

g = with_return()
print(next(g))

try:
    next(g)
except StopIteration as e:
    print("StopIteration の値:", e.value)
