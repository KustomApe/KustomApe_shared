nums = [1, 2, 2, 3, 3, 3]

result = []
for n in nums:
    if n not in result:
        result.append(n)

print(result)
