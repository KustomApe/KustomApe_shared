def show(**kwargs):
    print(kwargs, type(kwargs))
    for key, value in kwargs.items():
        print(f"{key} = {value}")


show(name="さとう", age=28)
