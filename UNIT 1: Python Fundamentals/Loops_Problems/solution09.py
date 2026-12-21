# Perfect Number Checker
#Q.9 Accept a number and check whether it is a perfect number or not. A perfect number is one whose factors (excluding itself) add up to the number. Example: 6 = 1 + 2 + 3.

n=int(input("Enter a number:"))

sum=0

for i in range(1,n):
    if n%i==0:
        sum=sum+i
print(f"In place factor number {i} value of sum is {sum}")    

if sum==n:
    print("Perfect number:",n)    
else :
    print("Not a perfect number:",n)      #ex.6,28,496,8128