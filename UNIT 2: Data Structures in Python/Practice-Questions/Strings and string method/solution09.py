# 9. Finding a Substring's Position
# Problem: Write a program that finds the position of the first occurrence of a substring in a string using find().

text = input("Enter a string: ")
sub = input("Enter substring: ")
position = text.find(sub)

if position == -1:
    print("Not found")
else:
    print("Found at index", position)