# 6. Checking for Digits Only
# Problem: Take a string as input and check whether it contains only digits using isdigit()

text = input("Enter a string: ")

if text.isdigit():
    print("Contains only digits")
else:
    print("Does not contain only digits")