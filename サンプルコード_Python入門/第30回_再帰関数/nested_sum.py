def total_sum(items):
    total = 0
    for item in items:
        if isinstance(item, list):
            total += total_sum(item)
        else:
            total += item
    return total


print(total_sum([1, [2, [3, 4]], 5]))
