# 1. Building a List with append()
# Problem: Create an empty list and use append() to add 5 numbers entered by the user.

numbers = []

for i in range(5):
    numbers.append(int(input("Enter a number: ")))

print(numbers)