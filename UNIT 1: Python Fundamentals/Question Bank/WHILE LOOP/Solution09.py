# Write a program to repeatedly calculate the sum of digits until a single-digit number is obtained.

num = int(input("Enter a number: "))

while num >= 10:
    total = 0
    while num > 0:
        total += num % 10
        num //= 10
    num = total

print("Single digit =", num)