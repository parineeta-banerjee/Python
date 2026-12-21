# Print a butterfly pattern using nested for loops.

n = 5
for row in range(1, 2 * n):
    i = row if row <= n else 2 * n - row
    for j in range(2 * n):
        if j < i or j >= 2 * n - i:
            print("*", end="")
        else:
            print(" ", end="")
    print()