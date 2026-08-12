print(f"{'順位':<4}{'商品':<12}{'売上':>12}{'構成比':>8}")
print("-" * 38)

for i, (name, amount) in enumerate(ranking, 1):
    share = amount / total * 100
    print(f"{i:<4}{name:<12}{amount:>11,}円{share:>7.1f}%")

print("-" * 38)
print(f"{'合計':<16}{total:>11,}円{100.0:>7.1f}%")
