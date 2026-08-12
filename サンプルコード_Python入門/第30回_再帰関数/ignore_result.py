def countup(n):
    if n > 3:
        return
    print(n)
    countup(n + 1)


countup(1)
