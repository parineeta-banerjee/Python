# 3. Fixed-Width Marks Display
# Problem: Take three subject marks as input and print them neatly formatted with fixed width using f-strings.

m1 = int(input("Maths marks: "))
m2 = int(input("Science marks: "))
m3 = int(input("English marks: "))

print(f"{'Maths':<10}{m1:>5}")
print(f"{'Science':<10}{m2:>5}")
print(f"{'English':<10}{m3:>5}")