def show_all(*args):
    for i, value in enumerate(args, 1):
        print(f"{i}番目：{value}")


show_all("a", "b", "c")
