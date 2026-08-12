lines = ["A\n", "B\n"]

with open("out.txt", "w", encoding="utf-8") as f:
    f.writelines(lines)

with open("out.txt", "r", encoding="utf-8") as f:
    print(repr(f.read()))
