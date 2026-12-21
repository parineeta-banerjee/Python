# Write a program to print all factors of a given number.
n=int(input("Enter a number:"))
fact=0
for i in range(1,n+1):
    if n%i==0:
        print("The factors of the given number:",i)

