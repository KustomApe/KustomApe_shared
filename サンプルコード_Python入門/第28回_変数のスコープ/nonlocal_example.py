def outer():
    x = "外側"

    def inner():
        nonlocal x
        x = "内側"

    inner()
    print(x)


outer()
