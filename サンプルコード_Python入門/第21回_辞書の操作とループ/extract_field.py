users = [
    {"name": "さとう", "age": 28},
    {"name": "たなか", "age": 35},
]

names = []
for user in users:
    names.append(user["name"])

print(names)
print(sum(user["age"] for user in users) / len(users))
