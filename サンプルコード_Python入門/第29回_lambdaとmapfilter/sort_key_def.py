def to_lower(w):
    return w.lower()


words = ["banana", "Apple", "cherry"]

print(sorted(words, key=to_lower))
