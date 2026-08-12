for value in ["10", "abc", "0"]:
    try:
        print(100 / int(value))
    except ValueError:
        print(f"{value}: 数値ではありません")
    except ZeroDivisionError:
        print(f"{value}: 0では割れません")
