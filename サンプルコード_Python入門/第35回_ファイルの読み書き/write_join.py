with open("out.txt", "w", encoding="utf-8") as f:
    f.write("\n".join(["X", "Y", "Z"]))

with open("out.txt", "r", encoding="utf-8") as f:
    print(repr(f.read()))
