scores = [80, -1, 95, 0, 60]

total = 0
count = 0

for s in scores:
    if s <= 0:
        continue
    total += s
    count += 1

print(f"{count}件の平均は{total / count:.1f}点です")
