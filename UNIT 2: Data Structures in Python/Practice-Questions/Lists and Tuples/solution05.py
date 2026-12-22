# 5. Tuple Unpacking

# Problem: Take two values as input and store them in a tuple, then unpack the tuple into two separate variables and print them.

# simple method

t=(10,20)

a,b=t

print("first value:",a)
print("second value:",b)

# by taking input from user

a = int(input("Enter first value: "))
b = int(input("Enter second value: "))

t = (a, b)

x, y = t

print("First value:", x)
print("Second value:", y)


