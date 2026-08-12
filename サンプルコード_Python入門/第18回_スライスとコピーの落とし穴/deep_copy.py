import copy

x = [[1, 2], [3, 4]]
z = copy.deepcopy(x)

z[0].append(99)

print(x)
print(z)
