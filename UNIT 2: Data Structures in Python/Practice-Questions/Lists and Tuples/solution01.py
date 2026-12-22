#   1. Creating and Measuring a List

# Problem: Create a list of 5 integers and print the list along with its length.

# simple method

n=[1,2,3,4,5]
print(n)
print(len(n))

# by taking lst as input from use
n=[]

for i in range(5):
    num=int(input("Enter a number:"))
    n.append(num)

print("list:",n)
print("length of lst:",len(n))