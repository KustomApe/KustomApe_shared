with open("out.txt", "w", encoding="utf-8") as f:
    f.write("1行目\n")
    f.write("2行目\n")

with open("out.txt", "r", encoding="utf-8") as f:
    print(repr(f.read()))
