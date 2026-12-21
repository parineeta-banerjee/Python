# 3. Checking the First Letter
# Problem: Take a string as input and check whether it starts with a capital letter.

text = input("Enter a string: ")

if text[:1].isupper():
    print("Starts with a capital letter")
else:
    print("Does not start with a capital letter")