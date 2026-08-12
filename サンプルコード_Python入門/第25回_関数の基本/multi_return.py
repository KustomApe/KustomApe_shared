def get_stats(nums):
    return sum(nums), max(nums), min(nums)


total, maximum, minimum = get_stats([1, 5, 3])

print(total, maximum, minimum)
