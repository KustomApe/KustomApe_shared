class Item:
    def __init__(self, name, tags=[]):
        self.name = name
        self.tags = tags

a = Item("A")
b = Item("B")
a.tags.append("新着")
print(a.tags, b.tags)
