users = [
    {"name": "sato", "age": 28, "active": True},
    {"name": "tanaka", "age": 35, "active": False},
]

names = [u["name"].upper() for u in users if u["active"] and u["age"] >= 20]

print(names)
