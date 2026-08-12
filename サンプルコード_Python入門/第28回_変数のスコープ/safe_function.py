def add_item(items):
    new_items = items.copy()
    new_items.append("追加")
    return new_items


data = ["元"]
result = add_item(data)

print(data)
print(result)
