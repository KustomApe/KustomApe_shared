def average(scores):
    print("scores =", scores)          # ← 追加
    total = 0
    for s in scores:
        total += s
    print("total =", total)            # ← 追加
    return total / len(scores)
