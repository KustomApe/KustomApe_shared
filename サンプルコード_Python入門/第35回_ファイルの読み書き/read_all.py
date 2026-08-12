with open("sample.txt", "w", encoding="utf-8") as f:
    f.write("1行目\n2行目\n3行目\n")

with open("sample.txt", "r", encoding="utf-8") as f:
    content = f.read()

print(repr(content))
