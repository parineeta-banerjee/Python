# Q.10 Write a program to find the largest and second-largest digits in a single traversal of the number.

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

print("Largest digit =", largest)
if second == -1:
    print("No second largest digit")
else:
    print("Second largest digit =", second)