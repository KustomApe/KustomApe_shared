class Cart:
    def __init__(self):
        self.items = []

    def add(self, item):
        self.items.append(item)

    def __len__(self):
        return len(self.items)

c = Cart()
print(len(c), bool(c))
c.add("マウス")
print(len(c), bool(c))

if c:
    print("カートに商品があります")
