# Right-Angled Triangle Pattern
#Problem: Print a right-angled triangle pattern of stars for n rows, where row i contains i stars.
#Expected Output (for n = 4):

# *
# * *
# * * *
# * * * *

n=int(input("Enter number of rows:"))
for i in range(1,n+1):
    for j in range(i):
        print("*",end=" ")
    print()    



