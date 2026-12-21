# Q.6 Write a programme to find the sum of digits at even positions and odd positions separately.

num = int(input("Enter a number: "))
position = 1
even_sum = 0
odd_sum = 0

while num > 0:
    digit = num % 10
    if position % 2 == 0:
        even_sum += digit
    else:
        odd_sum += digit
    position += 1
    num //= 10

print("Sum at even positions =", even_sum)
print("Sum at odd positions =", odd_sum)