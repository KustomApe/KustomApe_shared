import sys

lst = [i * i for i in range(1_000_000)]
gen = (i * i for i in range(1_000_000))

print("リスト:", sys.getsizeof(lst), "バイト")
print("ジェネレータ:", sys.getsizeof(gen), "バイト")
