last_month = {"さとう", "たなか", "すずき"}
this_month = {"たなか", "すずき", "あおき"}

print(sorted(last_month & this_month))
print(sorted(last_month - this_month))
print(sorted(this_month - last_month))
