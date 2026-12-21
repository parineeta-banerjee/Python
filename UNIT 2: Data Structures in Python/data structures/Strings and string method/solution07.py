# 7. Checking Prefix and Suffix
# Problem: Write a program to check whether a given string starts with "Py" and ends with "on".

text = input("Enter a string: ")

if text.startswith("Py") and text.endswith("on"):
    print("Yes")
else:
    print("No")