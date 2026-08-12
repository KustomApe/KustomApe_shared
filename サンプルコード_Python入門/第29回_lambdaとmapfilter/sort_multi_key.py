users = [
    {"name": "さとう", "age": 28, "score": 80},
    {"name": "たなか", "age": 35, "score": 95},
    {"name": "すずき", "age": 22, "score": 80},
]

result = sorted(users, key=lambda u: (-u["score"], u["age"]))

print([u["name"] for u in result])
