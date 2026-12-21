# Write a program to perform a circular shift of a number by one digit.

num = int(input("Enter a number: "))
last = num % 10
rest = num // 10
place = 1
temp = rest

while temp > 0:
    place *= 10
    temp //= 10

result = last * place + rest
print("After circular shift =", result)