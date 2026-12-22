# 8. Matrix Transpose
# Problem: Write a program that transposes a matrix (rows become columns) using nested loops.

matrix = [[1, 2, 3], [4, 5, 6]]
transpose = []

for c in range(len(matrix[0])):
    new_row = []
    for r in range(len(matrix)):
        new_row.append(matrix[r][c])
    transpose.append(new_row)

for row in transpose:
    print(row)