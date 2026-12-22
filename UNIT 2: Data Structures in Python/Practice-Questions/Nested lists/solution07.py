# 7. Row-wise Sum
# Problem: Given a nested list, print the sum of each individual row separately.

matrix = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]

for row in matrix:
    total = 0
    for item in row:
        total += item
    print(row, "Sum =", total)