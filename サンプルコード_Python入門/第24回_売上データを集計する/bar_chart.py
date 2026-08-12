for month in sorted(by_month):
    amount = by_month[month]
    bar = "■" * (amount // 50000)
    print(f"{month} {amount:>10,}円 {bar}")
