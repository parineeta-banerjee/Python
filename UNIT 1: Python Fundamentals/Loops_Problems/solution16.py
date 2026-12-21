# 16. Diamond Pattern
# Problem: Print a diamond pattern of stars for n rows, formed by an upward triangle followed by a downward triangle.
# Expected Output (for n = 3):

#   *
#  * *
# * * *
#  * *
#   *

n = int(input("Enter number of rows: "))

for i in range(1, n + 1):
    print(" " * (n - i) + "* " * i)

for i in range(n - 1, 0, -1):
    print(" " * (n - i) + "* " * i)