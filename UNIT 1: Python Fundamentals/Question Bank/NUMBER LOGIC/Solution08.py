# Q.8 Write a program to check whether the digits of a number are in increasing order.

num = int(input("Enter a number: "))
previous = 10

while num > 0:
    digit = num % 10
    if digit >= previous:
        print("Not in increasing order")
        break
    previous = digit
    num //= 10
else:
    print("In increasing order")