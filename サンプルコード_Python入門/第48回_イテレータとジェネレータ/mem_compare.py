import tracemalloc


def count_500_list(path):
    with open(path, encoding="utf-8") as f:
        lines = f.readlines()
    return sum(1 for line in lines if line.endswith("500\n"))


def count_500_gen(path):
    with open(path, encoding="utf-8") as f:
        return sum(1 for line in f if line.endswith("500\n"))


for name, func in [("readlines", count_500_list), ("ジェネレータ", count_500_gen)]:
    tracemalloc.start()
    result = func("access.log")
    current, peak = tracemalloc.get_traced_memory()
    tracemalloc.stop()
    print(f"{name}: 結果={result} ピークメモリ={peak / 1024 / 1024:.1f} MB")
