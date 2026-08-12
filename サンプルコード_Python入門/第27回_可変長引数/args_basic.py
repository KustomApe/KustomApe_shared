def total(*args):
    print(args)
    print(type(args))
    return sum(args)


print(total(1, 2, 3))
