# Write a program to check wheather a given number is a perfect number.

n=int(input("Enter a number:"))
sum=0
for i in range(1,n):
    if n%i==0:
        sum=sum+i

if sum==n:
    print("Perfect number")
else:
    print("Not a perfect number")
