def find_value(matrix, target):
    for row in matrix:
        for value in row:
            if value == target:
                return True
    return False


matrix = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]

print(find_value(matrix, 5))
print(find_value(matrix, 99))
