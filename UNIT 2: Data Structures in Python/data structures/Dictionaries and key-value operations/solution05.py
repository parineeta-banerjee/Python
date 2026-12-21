# 5. Tuple Unpacking
# Problem: Take two values as input and store them in a tuple, then unpack the tuple into two separate variables and print them.

prices = {"pen": 10, "book": 50, "bag": 500}
removed = prices.pop("book")

print("Removed value:", removed)
print(prices)