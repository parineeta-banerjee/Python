#   7. Point Coordinates Using a Tuple

# Problem: Create a tuple representing a point (x, y) and print its individual x and y coordinates using unpacking.

# simple method

point=(4,8)

x,y=point

print("x cordinate:",x)
print("y cordinate:",y)

# by taking input from user

x=int(input("enter x coordinate:"))
y=int(input("enter y coordinate:"))

point=(x,y)

a,b=point

print("x cordinate:",a)
print("y cordinate:",b)

