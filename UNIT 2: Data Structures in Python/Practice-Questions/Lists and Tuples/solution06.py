# 6. Sum of List Elements

# Problem: Given a list of prices, find and print the total using a for loop.

# simple method

prices=[1,2,3,4,5]
total=0

for i in prices:
    total=total+i
print("total:",total)

# by taking input from user

prices=[]

for i in range(5):
    num=int(input("enter prices:"))
    prices.append(num)

total=0

for i in prices:
    total=total+i

print("total:",total)
