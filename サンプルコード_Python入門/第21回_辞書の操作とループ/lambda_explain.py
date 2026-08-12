def get_score(item):
    return item[1]


scores = {"さとう": 80, "たなか": 95}

print(sorted(scores.items(), key=get_score))
print(sorted(scores.items(), key=lambda x: x[1]))
