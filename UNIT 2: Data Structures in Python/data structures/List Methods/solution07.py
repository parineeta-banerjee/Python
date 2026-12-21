# 7. Finding an Index
# Problem: Write a program that finds the index of a given value in a list using index().


numbers = [10, 20, 30, 40]
value = int(input("Enter value: "))

if value in numbers:
    print("Index =", numbers.index(value))
else:
    print("Value not found")