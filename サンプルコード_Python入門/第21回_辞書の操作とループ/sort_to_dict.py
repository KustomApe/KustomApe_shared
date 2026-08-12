scores = {"さとう": 80, "たなか": 95, "すずき": 60}

print(dict(sorted(scores.items(), key=lambda x: x[1], reverse=True)))
