# Prime Number Checker

#Q.10 Check whether a given number is prime or not.

# first method

n=int(input("Enter a number:"))
count=0
for i in range(1,n+1):
    if n%i==0:
     count=count+1
print(f"Total factor count of {n} is {count}")

if count==2:
   print(f"{n} is a Prime number ")
else:
   print(f"{n} is not a Prime number ")   

# second method


n=int(input("Enter a number:"))
is_prime=True
for i in range(2,n):
    if n%i==0:
        is_prime=False

if is_prime:
    print("prime number")
else:
    print("Not prime")

    


        

