# Q.7 Write a program to check whether the digits of a number even.

num = int(input("Enter a number: "))

while num > 0:
    if num % 10 % 2 != 0:
        print("All digits are not even")
        break
    num //= 10
else:
    print("All digits are even")