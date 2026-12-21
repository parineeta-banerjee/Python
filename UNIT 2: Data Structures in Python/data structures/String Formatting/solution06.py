# 6. Formatted Receipt Line
# Problem: Take a product name and price as input and print a formatted receipt line using an f-string.

product = input("Enter product name: ")
price = float(input("Enter price: "))
print(f"{product:<15} Rs. {price:>8.2f}")