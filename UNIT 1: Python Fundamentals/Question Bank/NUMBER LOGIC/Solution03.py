# Q.3 Write a program to check whether a number is an amstrong number.

num = int(input("Enter a number: "))
count = 0
temp = num

while temp > 0:
    count += 1
    temp //= 10

total = 0
temp = num

while temp > 0:
    total += (temp % 10) ** count
    temp //= 10

if total == num:
    print("Armstrong number")
else:
    print("Not an Armstrong number")