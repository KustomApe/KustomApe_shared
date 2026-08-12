nums = [1, 2, 3, 4]

print(sum(map(lambda n: n ** 2, nums)))
print(sum(n ** 2 for n in nums))
