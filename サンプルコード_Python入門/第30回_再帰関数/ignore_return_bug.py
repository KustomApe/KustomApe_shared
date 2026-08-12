def total(items):
    result = 0
    for item in items:
        if isinstance(item, list):
            total(item)
        else:
            result += item
    return result


print(total([1, [2, 3], 4]))
