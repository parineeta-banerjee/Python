# 5. Largest Element in a Nested List
# Problem: Write a program to find the largest element in a nested list.


matrix = [[3, 8, 1], [9, 4, 7], [2, 6, 5]]
largest = matrix[0][0]

for row in matrix:
    for item in row:
        if item > largest:
            largest = item

print("Largest =", largest)