nums = [10, 20, 30]
it = iter(nums)

print(type(it))
print(next(it))
print(next(it))
print(next(it))

try:
    print(next(it))
except StopIteration:
    print("StopIteration が起きました")
