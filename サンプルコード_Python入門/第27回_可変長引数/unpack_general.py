print(*[1, 2, 3], sep="-")

first, *rest = [1, 2, 3, 4]
print(first, rest)

combined = [*[1, 2], *[3, 4]]
print(combined)

merged = {**{"a": 1}, **{"b": 2}}
print(merged)
