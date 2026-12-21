# 9. Jagged List Row Lengths
# Problem: Given a jagged nested list (rows of different lengths), print the length of each row.

data = [[1, 2], [3, 4, 5, 6], [7]]

for row in data:
    print(row, "Length =", len(row))