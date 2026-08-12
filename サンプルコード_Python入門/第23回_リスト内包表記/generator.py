nums = [1, 2, 3, 4, 5]

gen = (n ** 2 for n in nums)

print(gen)
print(list(gen))
