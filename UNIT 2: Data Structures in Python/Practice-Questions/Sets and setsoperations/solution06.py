# 6. Checking a Subset
# Problem: Write a program to check whether one set is a subset of another using issubset().

a = {1, 2}
b = {1, 2, 3, 4}

if a.issubset(b):
    print("a is a subset of b")
else:
    print("a is not a subset of b")