def average(scores):
    breakpoint()
    total = 0
    for s in scores:
        total += s
    return total / len(scores)

print(average([80, 90, 70]))
