# 49. Power of a Number Using Recursion
# Problem: Write a recursive function that calculates base raised to the power exponent, without using the ** operator.

#base and exponent

def power(base,expo):
    if expo==0:
        return 1
    else:
        return base * power(base,expo-1)
print(power(5,4))