# Print the following inverted pattern using nested for loops:
# *****
# ****
# ***
# **
# *

for i in range(5, 0, -1):
    for j in range(i):
        print("*", end="")
    print()