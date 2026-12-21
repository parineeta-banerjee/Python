# 7. Aligned Price Table
# Problem: Write a program that prints a table of 3 items and their prices, aligned neatly using formatting.

items = [("Pen", 10), ("Notebook", 45.5), ("Bag", 499)]

print(f"{'Item':<10}{'Price':>8}")

for item, price in items:
    print(f"{item:<10}{price:>8.2f}")