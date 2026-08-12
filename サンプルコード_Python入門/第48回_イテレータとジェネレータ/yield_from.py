def gen():
    yield from [1, 2]
    yield from "ab"

print(list(gen()))
