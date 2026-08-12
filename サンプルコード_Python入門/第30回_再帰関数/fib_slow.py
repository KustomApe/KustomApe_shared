import time

def fib(n):
    if n <= 1:
        return n
    return fib(n - 1) + fib(n - 2)


start = time.perf_counter()
fib(30)
print(f"fib(30): {time.perf_counter() - start:.3f}秒")
