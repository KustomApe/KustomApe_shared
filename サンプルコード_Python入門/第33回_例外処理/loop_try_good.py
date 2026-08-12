values = ["1", "abc", "2"]

for value in values:
    try:
        print(int(value))
    except ValueError:
        print(f"{value}: スキップ")
