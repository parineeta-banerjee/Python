#   9. Searching for a Value in a List

# Problem: Given a list [10, 20, 30, 40], write a program that prints "Found" if 30 is present, otherwise prints "Not Found".

# simple method

n=[1,2,3,4,5]

if 3 in n:
    print("found")
else:
    print("not found")

# by taking user input

n=[]
for i in range(5):
    num=int(input("enter a number:"))
    n.append(num)

x=int(input("enter a no. to serach:"))

if x in n:
    print("found")
else:
    print("not found")