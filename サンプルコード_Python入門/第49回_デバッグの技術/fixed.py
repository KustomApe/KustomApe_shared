def average(scores):
    if not scores:
        return 0        # または例外を投げる。仕様として決める
    return sum(scores) / len(scores)
