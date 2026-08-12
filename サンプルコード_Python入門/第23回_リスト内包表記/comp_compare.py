nums = [1, 2, 3, 4, 5]

print([n for n in nums if n > 2])
print([n if n > 2 else 0 for n in nums])
