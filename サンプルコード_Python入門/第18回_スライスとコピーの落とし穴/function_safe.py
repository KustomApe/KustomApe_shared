def add_item(items):
    new_items = items.copy()
    new_items.append("追加")
    return new_items


original = ["元"]
result = add_item(original)

print(original)
print(result)
