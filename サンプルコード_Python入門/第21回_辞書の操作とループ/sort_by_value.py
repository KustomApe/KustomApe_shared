scores = {"さとう": 80, "たなか": 95, "すずき": 60}

print(sorted(scores.items(), key=lambda x: x[1]))
