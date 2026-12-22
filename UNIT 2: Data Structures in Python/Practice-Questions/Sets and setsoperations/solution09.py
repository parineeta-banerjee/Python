# 9. Common Elements Between Two Lists
# Problem: Given two lists, find the common elements between them by converting both to sets.


list1 = [1, 2, 3, 4, 5]
list2 = [4, 5, 6, 7]

common = set(list1) & set(list2)
print(common)