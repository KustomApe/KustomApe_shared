def divide(a, b):
    try:
        result = a / b
    except ZeroDivisionError:
        print("0では割れません")
    return result


print(divide(10, 2))
