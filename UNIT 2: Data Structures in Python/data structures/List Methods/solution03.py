# 3. Removing a Value Safely
# Problem: Write a program that removes a specific value from a list using remove(), and handles the case where the value does not exist.

numbers = [10, 20, 30, 40]
value = int(input("Enter value to remove: "))

if value in numbers:
    numbers.remove(value)
    print(numbers)
else:
    print("Value not found")