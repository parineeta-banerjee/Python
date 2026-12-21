# Write a program to find the sum of prime numbers between 1 and n.

n=int(input("Enter a number:"))
total=0

for i in range(2,n+1):
    prime=True
    for j in range(2,i):
        if i%j==0:
            prime=False
            break
    if prime:
        total=total+i
print("Sum of prime numbers=",total)
