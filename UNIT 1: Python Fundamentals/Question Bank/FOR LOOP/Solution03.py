# Q.3 Write a program to print all numbers between 1 and n that are divible by both 3 and 5.

n=int(input("Enter a number: "))

for i in range(1,n+1):
    if i%3==0 and i%5==0:
        print(i)

