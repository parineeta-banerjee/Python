# 47. Factorial Using Recursion
# Problem: Write a recursive function to calculate the factorial of a given number.

def factorial(n):
    if n <= 1:
        return 1
    return n * factorial(n - 1)


num = int(input("Enter a number: "))

if num < 0:
    print("Factorial is not defined for negative numbers")
else:
    print("Factorial =", factorial(num))