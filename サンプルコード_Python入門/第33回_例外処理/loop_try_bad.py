values = ["1", "abc", "2"]

try:
    for value in values:
        print(int(value))
except ValueError:
    print("エラー")
