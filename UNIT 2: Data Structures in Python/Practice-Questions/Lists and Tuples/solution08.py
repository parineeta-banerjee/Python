#   8. Converting Between List and Tuple

# Problem: Write a program to convert a list into a tuple and a tuple into a list.

# simple method

n=[1,2,3,4,5]
print("list:",n)

t=tuple(n)
print("tuple:",t)

l=list(t)
print("list again:",l)

# by taking user input

n=input("enter no. seperated by spaces:").split()
n=[int(i) for i in n]

print("list:",n)

t=tuple(n)
print("tuple:",t)

l=list(t)
print("list again:",l)
