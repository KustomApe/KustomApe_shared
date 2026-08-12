with open("sample.txt", "r", encoding="utf-8") as f:
    lines = [line.rstrip() for line in f]

print(lines)
