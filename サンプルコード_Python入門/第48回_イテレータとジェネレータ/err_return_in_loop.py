def wrong(n):
    for i in range(n):
        return i          # ← 1つ返して終わってしまう

def right(n):
    for i in range(n):
        yield i

print(wrong(3))
print(list(right(3)))
