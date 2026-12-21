#   2. Replacing a List Element

# Problem: Given a list of numbers, replace the element at index 2 with a new value and print the updated list.

# simple method

n=[5,4,3,2,1]
n[2]=int(input("enter new number:"))
print(n)

# by taking input from user

n=[]

for i in range(5):
    num=int(input("enter a number:"))
    n.append(num)

print("Original list:",n)

new_value=int(input("new value:"))
n[2]=new_value

print("Updated list:",n)