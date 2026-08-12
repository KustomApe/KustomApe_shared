matrix = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]

found = False

for row in matrix:
    for value in row:
        if value == 5:
            found = True
            break
    if found:
        break

print(f"見つかった: {found}")
