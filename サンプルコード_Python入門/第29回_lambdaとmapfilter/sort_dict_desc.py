users = [
    {"name": "さとう", "score": 80},
    {"name": "たなか", "score": 95},
    {"name": "すずき", "score": 80},
]

by_score = sorted(users, key=lambda u: u["score"], reverse=True)

print([u["name"] for u in by_score])
