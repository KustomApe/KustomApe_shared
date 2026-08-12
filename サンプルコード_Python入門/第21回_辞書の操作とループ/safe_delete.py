scores = {"a": 1, "b": 2}

for key in list(scores.keys()):
    if scores[key] == 1:
        del scores[key]

print(scores)
