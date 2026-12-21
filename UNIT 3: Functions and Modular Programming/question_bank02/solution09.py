# 9. Function Returning Multiple Values
# Problem: Write a function that takes three numbers and returns both their sum and their average.

def sum_and_average(a, b, c):
    total = a + b + c
    average = total / 3
    return total, average


x = float(input("Enter first number: "))
y = float(input("Enter second number: "))
z = float(input("Enter third number: "))

total, average = sum_and_average(x, y, z)

print("Sum =", total)
print(f"Average = {average:.2f}")