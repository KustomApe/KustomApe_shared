def add_item(items):
    items.append("追加")
    return items


original = ["元"]
result = add_item(original)

print(original)
print(result)
