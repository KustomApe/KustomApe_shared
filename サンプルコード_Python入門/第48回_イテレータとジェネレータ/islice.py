import itertools

def infinite():
    n = 1
    while True:
        yield n
        n += 1

print(list(itertools.islice(infinite(), 5)))
