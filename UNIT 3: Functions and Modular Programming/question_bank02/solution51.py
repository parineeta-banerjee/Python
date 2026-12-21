#51. Fibonacci Sequence Using     Recursion

# Problem: Write a recursive function that returns the nth Fibonacci number, and print the first 10 Fibonacci numbers using it.

def fib(n):
    if n<=0:
        return 0
    elif n==1:
        return 1
    else:
        return fib(n-1)+fib(n-2)

z=int(input("Enter a number:"))
for i in range(0,z+1):
    print(fib(i),end=" ")

# recursion dont work properly for bigger numbers like 78 .