nums = [10, 20, 30]
it = iter(nums)

print(iter(nums) is nums)
print(iter(it) is it)
