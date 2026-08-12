def register(name, age):
    if age < 0:
        return None
    return {"name": name, "age": age}


user = register("さとう", -1)
print(user)
print(user["name"])
