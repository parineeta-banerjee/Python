#  Q.1 Write a program to reverse a number without converting it into a string.

num = int(input("Enter a number: "))
rev = 0

while num > 0:
    rev = rev * 10 + num % 10
    num //= 10

print("Reversed number =", rev)