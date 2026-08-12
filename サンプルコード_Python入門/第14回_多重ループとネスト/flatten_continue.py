data = [[1, 2], [], [3, 4]]

for row in data:
    if not row:
        continue
    for value in row:
        print(value, end=" ")

print()
