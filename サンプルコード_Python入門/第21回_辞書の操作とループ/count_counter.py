from collections import Counter

fruits = ["りんご", "みかん", "りんご", "ぶどう", "りんご"]

print(Counter(fruits))
print(Counter(fruits).most_common(2))
