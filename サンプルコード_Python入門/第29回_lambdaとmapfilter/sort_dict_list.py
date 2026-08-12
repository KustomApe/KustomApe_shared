users = [
    {"name": "さとう", "age": 28, "score": 80},
    {"name": "たなか", "age": 35, "score": 95},
    {"name": "すずき", "age": 22, "score": 80},
]

by_age = sorted(users, key=lambda u: u["age"])

print([u["name"] for u in by_age])
