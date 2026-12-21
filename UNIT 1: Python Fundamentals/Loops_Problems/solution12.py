#12. Inverted Right-Angled Triangle Pattern
# Problem: Print an inverted right-angled triangle pattern of stars for n rows, where the number of stars decreases each row.
# Expected Output (for n = 4):

# * * * *
# * * *
# * *
# *

n=int(input("Enter number of rows:"))
for i in range(n,0,-1):
     for j in range(1,i+1):
        print("*",end=" ")
        print()