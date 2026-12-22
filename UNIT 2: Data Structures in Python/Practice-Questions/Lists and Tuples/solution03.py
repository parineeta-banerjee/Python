# 3. Checking Membership in a List

# Problem: Write a program that checks whether a given item exists in a list using the `in` operator.

# simple method

n=[2,9,6,8,4]
odd=9 or 3
print(odd in n)

# by taking input from user
n=[]

for i in range(5):
    num=int(input("enter a number:"))
    n.append(num)

n1=int(input("enter a number to check:"))
print("given lst:",n)
print("checking for n1 in n:",n1 in n)

