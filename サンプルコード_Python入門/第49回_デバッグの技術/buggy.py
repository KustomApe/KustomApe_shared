def average(scores):
    total = 0
    for s in scores:
        total += s
    return total / len(scores)


def summarize(records):
    result = {}
    for r in records:
        name = r["name"]
        result[name] = average(r["scores"])
    return result


records = [
    {"name": "さとう", "scores": [80, 90, 70]},
    {"name": "たなか", "scores": []},
]
print(summarize(records))
