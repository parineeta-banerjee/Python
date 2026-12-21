# Q.4 Write a programme to find the frequency of every digit present in a number.

num = int(input("Enter a number: "))

for d in range(10):
    count = 0
    temp = num
    while temp > 0:
        if temp % 10 == d:
            count += 1
        temp //= 10
    if count > 0:
        print(d, "appears", count, "times")