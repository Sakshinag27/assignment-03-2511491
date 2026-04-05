# Assignment — Part 2: Data Structures

menu = {
    "Paneer Tikka":   {"category": "Starters",  "price": 180.0, "available": True},
    "Chicken Wings":  {"category": "Starters",  "price": 220.0, "available": False},
    "Veg Soup":       {"category": "Starters",  "price": 120.0, "available": True},
    "Butter Chicken": {"category": "Mains",     "price": 320.0, "available": True},
    "Dal Tadka":      {"category": "Mains",     "price": 180.0, "available": True},
    "Veg Biryani":    {"category": "Mains",     "price": 250.0, "available": True},
    "Garlic Naan":    {"category": "Mains",     "price":  40.0, "available": True},
    "Gulab Jamun":    {"category": "Desserts",  "price":  90.0, "available": True},
    "Rasgulla":       {"category": "Desserts",  "price":  80.0, "available": True},
    "Ice Cream":      {"category": "Desserts",  "price": 110.0, "available": False},
}

inventory = {
    "Paneer Tikka":   {"stock": 10, "reorder_level": 3},
    "Chicken Wings":  {"stock":  8, "reorder_level": 2},
    "Veg Soup":       {"stock": 15, "reorder_level": 5},
    "Butter Chicken": {"stock": 12, "reorder_level": 4},
    "Dal Tadka":      {"stock": 20, "reorder_level": 5},
    "Veg Biryani":    {"stock":  6, "reorder_level": 3},
    "Garlic Naan":    {"stock": 30, "reorder_level": 10},
    "Gulab Jamun":    {"stock":  5, "reorder_level": 2},
    "Rasgulla":       {"stock":  4, "reorder_level": 3},
    "Ice Cream":      {"stock":  7, "reorder_level": 4},
}

sales_log = {
    "2025-01-01": [
        {"order_id": 1,  "items": ["Paneer Tikka", "Garlic Naan"],          "total": 220.0},
        {"order_id": 2,  "items": ["Gulab Jamun", "Veg Soup"],              "total": 210.0},
        {"order_id": 3,  "items": ["Butter Chicken", "Garlic Naan"],        "total": 360.0},
    ],
    "2025-01-02": [
        {"order_id": 4,  "items": ["Dal Tadka", "Garlic Naan"],             "total": 220.0},
        {"order_id": 5,  "items": ["Veg Biryani", "Gulab Jamun"],           "total": 340.0},
    ],
    "2025-01-03": [
        {"order_id": 6,  "items": ["Paneer Tikka", "Rasgulla"],             "total": 260.0},
        {"order_id": 7,  "items": ["Butter Chicken", "Veg Biryani"],        "total": 570.0},
        {"order_id": 8,  "items": ["Garlic Naan", "Gulab Jamun"],           "total": 130.0},
    ],
    "2025-01-04": [
        {"order_id": 9,  "items": ["Dal Tadka", "Garlic Naan", "Rasgulla"], "total": 300.0},
        {"order_id": 10, "items": ["Paneer Tikka", "Gulab Jamun"],          "total": 270.0},
    ],
}

# Task 1 — Explore the Menu
#1 Print the full menu grouped by category
categories = set(item["category"] for item in menu.values())

for category in categories:
    print(f"\n==============={category}===============")
    for item, details in menu.items():
        if details["category"] == category:
            status = "Available" if details["available"] else "Unavailable"
            print(f"{item} \t₹{details["price"]} \t[{status}]")

#2 Using Dictionary Methods

#2.1 Print total number of items in the menu
print("Total number of items in the menu: ", f"{len(menu)}")

available_count = 0
most_expensive_item_price = 0
most_expensive_item_name = ""
under_150_items = {}
for item, details in menu.items():
    if details["available"]:
        available_count += 1

    if details["price"] > most_expensive_item_price:
        most_expensive_item_price = details["price"]
        most_expensive_item_name = item
    
    if details["price"] < 150:
        under_150_items[item] = details["price"]

#2.2 Print total number of available items
print("Available Items: ", available_count)

#2.3 Print most expensive item
print("Most Expensive Item: ", most_expensive_item_name, "-", most_expensive_item_price)

#2.4 All items priced under ₹150
print("\nPrint all items which are below ₹150")
for name, price in under_150_items.items():
   print(f"{name} - {price}")


# Task 2 — Cart Operations
cart = []

#1 Logic to add an item
def add_item(cart, menu, item_name, quantity):
    # Check if the item exists in menu
    if item_name not in menu:
        print(f"{item_name} does not exist in menu")
        return
    
    # Check if the item is marked as available.
    if not menu[item_name]["available"]:
        print(f"{item_name} is unavailable")
        return

    # If the item is already in the cart, increase its quantity
    for item in cart:
        if item["item"] == item_name:
            item["quantity"] += quantity
            item["price"] = menu[item_name]["price"] * item["quantity"]
            return
    
    # Add Item
    cart.append({
        "item": item_name,
        "quantity": quantity,
        "price": menu[item_name]["price"] * quantity
    })

#2 Logic to remove an item
def remove_item(cart, item_name):
    for item in cart:
        if item["item"] == item_name:
            cart.remove(item)
            return
        
    print(f"{item_name} not in cart")

# Print cart
def print_cart(cart):
    print("\nCart:")
    for item in cart:
        print(item)

def print_summary(cart):
    print("\n========== Order Summary ==========")
    subtotal = 0

    for item in cart:
        subtotal += item["price"]
        print(f"{item['item']} \tx{item['quantity']} \t₹{item['price']}")

    gst = subtotal * 0.05
    total_payable = subtotal + gst
    print("-" * 35)
    print(f"Subtotal: \t\t₹{subtotal}")
    print(f"gst (5%): \t\t₹{gst}")
    print(f"Total payable: \t\t₹{total_payable}")
    print("=" * 35)

# Simulation
add_item(cart, menu, "Paneer Tikka", 2)
print_cart(cart)

add_item(cart, menu, "Gulab Jamun", 2)
print_cart(cart)

add_item(cart, menu, "Paneer Tikka", 1)
print_cart(cart)

add_item(cart, menu, "Mystery Burger", 1)
print_cart(cart)

add_item(cart, menu, "Chicken Wings", 1)
print_cart(cart)

remove_item(cart, "Gulab Jamun")
print_cart(cart)

print_summary(cart)

# Task 3 — Inventory Tracker with Deep Copy
import copy

inventory_backup = copy.deepcopy(inventory)

# To prove deep copy
inventory["Butter Chicken"]["stock"] = 5

print("Original Inventory: ", inventory["Butter Chicken"]["stock"])
print("Backup Inventory: ", inventory_backup["Butter Chicken"]["stock"])

# Restore inventory
inventory = copy.deepcopy(inventory_backup)
print(cart)

# Simulate order fulfilment: deduct the quantities from the final cart in Task 2 from the corresponding items in inventory
for item in cart:
    name = item["item"]
    qty = item["quantity"]

    if name in inventory:
        if inventory[name]["stock"] >= qty:
            inventory[name]["stock"] -=qty
        else:
            print(f"Warning: Only {inventory[name]["stock"]} {name} available")
    else:
        print(f"{name} is not present in inventory")

# Reorder alert
for item, details in inventory.items():
    # eg: make manual changes in stock for Paneer Tikka
    if item == "Paneer Tikka":
        details["reorder_level"] = 8 # So that reorder alert gets printed
    if details["stock"] <= details["reorder_level"]:
        print(f"⚠ Reorder Alert: {item} - Only {details['stock']} left (reorder level: {details['reorder_level']})")

# Print both inventories
print("\nFinal Inventory: ", inventory)
print("\nBackup Inventory: ", inventory_backup)

# Task 4 — Daily Sales Log Analysis
#4.1 Print total revenue per day
revenue_per_day = {}

best_selling_day = ""
best_selling_revenue = 0

for date, orders in sales_log.items():
    total = 0
    for order in orders:
        total += order["total"]
    revenue_per_day[date] = total

print("Revenue per day: ")
for date, total in revenue_per_day.items():
    print(f"{date}: ₹{total}")
    if total > best_selling_revenue:
        best_selling_day = date
        best_selling_revenue = total

#4.2 Print the best-selling day
print("Best selling day: ", best_selling_day)

# Most ordered item
item_count = {}

for orders in sales_log.values():
    for order in orders:
        for item in order["items"]:
            item_count[item] = item_count.get(item, 0) + 1

#4.3 Print most ordered item
print("Most ordered Item: ", max(item_count, key=item_count.get))

#4.4 Add the following new day to sales_log and then reprint the revenue-per-day table and best-selling day to show the stats update correctly
sales_log["2025-01-05"] = [
    {"order_id": 11, "items": ["Butter Chicken", "Gulab Jamun", "Garlic Naan"], "total": 490.0},
    {"order_id": 12, "items": ["Paneer Tikka", "Rasgulla"],                     "total": 260.0},
]

for date, orders in sales_log.items():
    if date not in revenue_per_day:
        total = 0
        for order in orders:
            total += order["total"]
        revenue_per_day[date] = total

# Updated revenue per day
print("Updated Revenue per day: ")
for date, total in revenue_per_day.items():
    print(f"{date}: ₹{total}")

# max revenue overall
print("Max revenue overall: ", max(revenue_per_day, key=revenue_per_day.get))

# numbered list using enumerate
count = 1

print("\nAll Orders: ")

for date, orders in sales_log.items():
    for i, order in enumerate(orders, start = count):
        items = ", ".join(order["items"])
        print(f"{i}. [{date}] Order #{order['order_id']} - ₹{order['total']:.2f} - Items: {items}")

    count += len(orders)