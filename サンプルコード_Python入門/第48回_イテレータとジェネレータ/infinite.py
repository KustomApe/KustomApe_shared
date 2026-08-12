def infinite():
    n = 1
    while True:
        yield n
        n += 1

for x in infinite():
    if x > 5:
        break
    print(x, end=" ")
print()
