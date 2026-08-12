def divide(a, b):
    try:
        return a / b
    except ZeroDivisionError:
        print("0では割れません")
        return 0


print(divide(10, 2))
print(divide(10, 0))
