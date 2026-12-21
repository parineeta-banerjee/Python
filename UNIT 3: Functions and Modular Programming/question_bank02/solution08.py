# 8. Difference Between print() and return
# Problem: Write two versions of a function that adds two numbers — one using print() and one using return. Show what happens when you try to use the result of each in further calculations.

def add_with_print(a, b):
    print(a + b)


def add_with_return(a, b):
    return a + b


# print() version: shows the sum but returns None
result1 = add_with_print(5, 3)
print("Stored value:", result1)

# print(result1 * 2)
# Removing the # above gives a TypeError, because result1 is None

# return version: the sum can be used again
result2 = add_with_return(5, 3)
print("Stored value:", result2)
print("Double:", result2 * 2)