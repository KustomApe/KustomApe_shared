fruits = ["りんご", "みかん", "りんご", "ぶどう", "りんご"]

counts = {}

for fruit in fruits:
    if fruit in counts:
        counts[fruit] += 1
    else:
        counts[fruit] = 1

print(counts)
