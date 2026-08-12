def countdown(n):
    if n == 0:
        print("発射")
        return
    print(n)
    countdown(n - 1)


countdown(3)
