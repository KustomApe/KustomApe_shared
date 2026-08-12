f = open("sample.txt", "r", encoding="utf-8")
print(f.closed)
f.close()
print(f.closed)
