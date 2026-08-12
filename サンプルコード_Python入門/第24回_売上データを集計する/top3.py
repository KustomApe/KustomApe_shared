ranking = sorted(by_product.items(), key=lambda x: x[1], reverse=True)

for i, (name, amount) in enumerate(ranking[:3], 1):
    print(f"{i}位 {name} {amount:,}円")
