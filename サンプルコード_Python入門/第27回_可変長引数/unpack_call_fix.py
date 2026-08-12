def total(*args):
    print(args)
    return sum(args)


nums = [1, 2, 3]

print(total(*nums))
