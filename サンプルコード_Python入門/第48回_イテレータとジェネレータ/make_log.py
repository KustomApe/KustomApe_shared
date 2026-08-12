import random

random.seed(0)

with open("access.log", "w", encoding="utf-8") as f:
    for i in range(200_000):
        code = random.choice([200, 200, 200, 200, 404, 500])
        f.write(f"2026-07-30 10:00:00 GET /page{i % 50} {code}\n")
