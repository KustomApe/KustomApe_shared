import time
from functools import lru_cache


@lru_cache
def fib_fast(n):
    if n <= 1:
        return n
    return fib_fast(n - 1) + fib_fast(n - 2)


start = time.perf_counter()
fib_fast(30)
print(f"fib_fast(30): {time.perf_counter() - start:.6f}秒")

print(fib_fast(100))
