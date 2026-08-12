fruits = ["りんご", "みかん", "りんご", "ぶどう", "りんご"]

counts = {}

for fruit in fruits:
    counts[fruit] = counts.get(fruit, 0) + 1

print(counts)
