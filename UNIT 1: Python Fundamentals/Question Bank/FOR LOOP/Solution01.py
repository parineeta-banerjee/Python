# Q.1 Write a program to find the sum of all even numbers between 1 and n.

n=int(input("Enter a number:"))
sum=0
for i in range(1,n+1):
    if i%2==0:
     sum=sum+i
print(f"sum of even numbers is ",sum)
