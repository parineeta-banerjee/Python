# 4. Trace the Output: Mutable vs Immutable Arguments
# Problem: Predict what gets printed for `num` and `data` after both functions run, and explain the difference in behavior:

# Answer

def modify_number(n):
    n += 10

def modify_list(lst):
    lst.append(10)

num = 5
data = [5]

modify_number(num)
modify_list(data)

print(num)   # 5
print(data)  # [5, 10]

# int is immutable: n += 10 creates a new object, so num does not change.
# list is mutable: append() changes the same list that data refers to.