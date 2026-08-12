def print_row(i):
    for j in range(1, 10):
        print(f"{i * j:3}", end="")
    print()


for i in range(1, 4):
    print_row(i)
