def process(values):
    total = 0
    for value in values:
        try:
            total += int(value)
        except ValueError:
            print(f"{value} は数値でないため無視します")
    return total


print(process(["1", "abc", "2"]))
