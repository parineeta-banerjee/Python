# 7. Function with *args
# Problem: Write a function that takes variable number of arguments and returns their sum.

def add(*args):
    return sum(args)

print(add(0,1,2,3,4))
print(add(10,20,30))