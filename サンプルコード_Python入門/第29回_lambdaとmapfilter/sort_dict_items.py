scores = {"さとう": 80, "たなか": 95}

print(sorted(scores.items(), key=lambda x: x[1], reverse=True))
