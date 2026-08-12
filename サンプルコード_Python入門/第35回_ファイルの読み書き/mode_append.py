with open("sample.txt", "w", encoding="utf-8") as f:
    f.write("1行目\n")
    f.write("2行目\n")

with open("sample.txt", "a", encoding="utf-8") as f:
    f.write("3行目\n")

with open("sample.txt", "r", encoding="utf-8") as f:
    print(f.read())
