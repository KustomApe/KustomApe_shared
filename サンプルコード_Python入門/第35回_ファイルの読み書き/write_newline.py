with open("out.txt", "w", encoding="utf-8") as f:
    f.write("1行目")
    f.write("2行目")

with open("out.txt", "r", encoding="utf-8") as f:
    print(repr(f.read()))
