# Write a program to find the frequency of a given digit in a number.

num = int(input("Enter a number: "))
target = int(input("Enter the digit to count: "))
count = 0

while num > 0:
    if num % 10 == target:
        count += 1
    num //= 10

print("Frequency =", count)