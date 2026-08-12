def total(*args):
    print(args, type(args))
    return sum(args)


print(total(1, 2, 3, 4, 5))
print(total())
