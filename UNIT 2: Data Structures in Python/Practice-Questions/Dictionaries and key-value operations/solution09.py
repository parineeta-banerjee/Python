# 9. Searching for a Value in a List
# Problem: Given a list [10, 20, 30, 40], write a program that prints "Found" if 30 is present, otherwise prints "Not Found".

stock = {"apple": 30, "banana": 50, "mango": 20}
highest_item = ""
highest = -1

for item, quantity in stock.items():
    if quantity > highest:
        highest = quantity
        highest_item = item

print(highest_item, "=", highest)