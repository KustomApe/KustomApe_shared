def mixed(a, b=2, *args, **kwargs):
    print(a, b, args, kwargs)


mixed(1)
mixed(1, 20)
mixed(1, 20, 30, 40)
mixed(1, 20, 30, x=1, y=2)
