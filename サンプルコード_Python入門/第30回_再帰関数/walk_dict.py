data = {"a": 1, "b": {"c": 2, "d": {"e": 3}}}


def walk(d, depth=0):
    for key, value in d.items():
        print("  " * depth + str(key))
        if isinstance(value, dict):
            walk(value, depth + 1)


walk(data)
