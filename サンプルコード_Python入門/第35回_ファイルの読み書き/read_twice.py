with open("sample.txt", "w", encoding="utf-8") as f:
    f.write("内容\n")

with open("sample.txt", "r", encoding="utf-8") as f:
    print(repr(f.read()))
    print(repr(f.read()))
