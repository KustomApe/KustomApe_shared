nums = [1, 2, 3, 4]

print(list(map(lambda n: n * 2, nums)))
print([n * 2 for n in nums])

print(list(filter(lambda n: n % 2 == 0, nums)))
print([n for n in nums if n % 2 == 0])
