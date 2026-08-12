import time

big_list = list(range(200000))
big_set = set(big_list)

start = time.perf_counter()
199999 in big_list
list_time = time.perf_counter() - start

start = time.perf_counter()
199999 in big_set
set_time = time.perf_counter() - start

print(f"list: {list_time * 1000:.3f}ms")
print(f"set:  {set_time * 1000:.5f}ms")
