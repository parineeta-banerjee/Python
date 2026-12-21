# Print a hollow diamond pattern using stars.

n = 5
for row in range(1, 2 * n):
    i = row if row <= n else 2 * n - row
    for s in range(n - i):
        print(" ", end="")
    for j in range(2 * i - 1):
        if j == 0 or j == 2 * i - 2:
            print("*", end="")
        else:
            print(" ", end="")
    print()