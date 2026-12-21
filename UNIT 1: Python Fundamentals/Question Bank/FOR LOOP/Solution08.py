#Write a programe to calculate the factorial of a number using only a for loop.

n=int(input("Enter a number:"))

fact=1
for i in range(1,n+1):   
   fact=fact*i
print(f"Factorial of {n} is :{fact}")