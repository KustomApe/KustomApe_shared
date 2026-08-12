def collect(n, result=None):
    if result is None:
        result = []
    if n == 0:
        return result
    result.append(n)
    return collect(n - 1, result)


print(collect(3))
print(collect(3))
