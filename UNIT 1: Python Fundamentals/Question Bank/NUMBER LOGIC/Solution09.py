# Q.9 Write a program to find the difference between the largest and smallest digit to a  number.

num = int(input("Enter a number: "))
largest = 0
smallest = 9

while num > 0:
    digit = num % 10
    if digit > largest:
        largest = digit
    if digit < smallest:
        smallest = digit
    num //= 10

print("Difference =", largest - smallest)