# # Remove Duplicates from Sorted Array
# # Remove duplicates from a sorted list in place, so each element appears only once.

matrix = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
r = int(input("Enter row (0-2): "))
c = int(input("Enter column (0-2): "))

if 0 <= r < 3 and 0 <= c < 3:
    print(matrix[r][c])
else:
    print("Invalid position")