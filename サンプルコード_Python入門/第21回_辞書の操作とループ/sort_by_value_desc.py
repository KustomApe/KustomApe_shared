scores = {"さとう": 80, "たなか": 95, "すずき": 60}

ranking = sorted(scores.items(), key=lambda x: x[1], reverse=True)

for i, (name, score) in enumerate(ranking, 1):
    print(f"{i}位 {name} {score}点")
