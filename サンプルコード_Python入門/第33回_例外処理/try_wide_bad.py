def process(values):
    try:
        total = 0
        for value in values:
            total += int(value)
        average = total / len(values)
        return f"平均は{average}です"
    except ValueError:
        return "エラーが発生しました"


print(process(["1", "2"]))
print(process(["1", "abc"]))
