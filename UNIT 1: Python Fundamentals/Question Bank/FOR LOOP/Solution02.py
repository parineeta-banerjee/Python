# Q.2 Write a program to find the sum of all numbers between 1 and n that are divisible by 3.

n=int(input("Enter a number:"))
sum=0
for i in range(1,n+1):
    if i%3==0:
        sum=sum+i
print(f"Sum of all numbers between 1 and n that are divisible by 3 is",sum)        
