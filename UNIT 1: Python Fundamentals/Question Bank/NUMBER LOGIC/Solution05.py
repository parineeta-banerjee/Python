# Q.5 Write a program to find the second largest digit of a number without sorting.

num = int(input("Enter a number: "))
largest = -1
second = -1

while num > 0:
    digit = num % 10
    if digit > largest:
        second = largest
        largest = digit
    elif digit > second and digit != largest:
        second = digit
    num //= 10

if second == -1:
    print("No second largest digit")
else:
    print("Second largest digit =", second)