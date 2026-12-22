# 10. Replacing a Word
# Problem: Take a string as input and replace all occurrences of a specific word with another word using replace().

text = input("Enter a sentence: ")
old = input("Word to replace: ")
new = input("New word: ")
print(text.replace(old, new))