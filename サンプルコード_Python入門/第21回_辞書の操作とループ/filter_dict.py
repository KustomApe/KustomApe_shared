users = [
    {"name": "さとう", "age": 28},
    {"name": "たなか", "age": 35},
]

for user in users:
    if user["age"] >= 30:
        print(user["name"])
