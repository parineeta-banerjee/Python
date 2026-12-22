# 2. Counting Vowels
# Problem: Write a program to count the number of vowels in a given string.

text = input("Enter a string: ")
count = 0

for ch in text.lower():
    if ch in "aeiou":
        count += 1

print("Vowels =", count)