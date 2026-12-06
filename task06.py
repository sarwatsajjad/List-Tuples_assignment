items = ["pen", "pencil", "eraser", "pen", "ruler", "sharpener"]
items.remove("pen")
print(items)
popped_item = items.pop(2)
print(popped_item, items)
popped_item = items.pop()
print(popped_item, items)
del items[0]
print(items)
items.clear()
print(items, len(items))
