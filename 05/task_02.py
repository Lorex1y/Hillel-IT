orders = [
    ["milk", "bread"],
    ["tomatoes", "cucumbers"],
    ["bread", "milk"],
    ["coke", "pepsi"],
    ["pepsi", "coke"],
    ["chips", "cake"]

]

unique_orders = {frozenset(order) for order in orders}
print(sorted([sorted(order) for order in unique_orders]))
print(len(unique_orders))

