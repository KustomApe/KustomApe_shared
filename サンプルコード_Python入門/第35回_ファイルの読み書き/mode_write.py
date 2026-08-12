with open("sample.txt", "w", encoding="utf-8") as f:
    f.write("上書きした\n")

with open("sample.txt", "r", encoding="utf-8") as f:
    print(f.read())
