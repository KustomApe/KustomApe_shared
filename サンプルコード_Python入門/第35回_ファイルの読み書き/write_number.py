count = 42

with open("out.txt", "w", encoding="utf-8") as f:
    f.write(f"{count}\n")

with open("out.txt", "r", encoding="utf-8") as f:
    print(repr(f.read()))
