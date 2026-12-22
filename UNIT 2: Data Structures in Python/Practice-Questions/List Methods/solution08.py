# 8. Copying a List Safely
# Problem: Create a copy of a list using copy(), modify the copy, and show that the original list remains unchanged.


original = [1, 2, 3]
duplicate = original.copy()
duplicate.append(4)

print("Original:", original)
print("Copy:", duplicate)