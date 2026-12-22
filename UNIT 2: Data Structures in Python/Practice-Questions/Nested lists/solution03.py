# 3. Sum of All Elements
# Problem: Write a program to calculate the sum of all elements in a nested list.

matrix = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
total = 0

for row in matrix:
    for item in row:
        total += item

print("Sum =", total)