# 10. Counting a Value Across a Nested List
# Problem: Write a program to count how many times a specific value appears across an entire nested list.

matrix = [[1, 2, 3], [2, 4, 2], [5, 2, 6]]
value = int(input("Enter value to count: "))
count = 0

for row in matrix:
    count += row.count(value)

print("Count =", count)