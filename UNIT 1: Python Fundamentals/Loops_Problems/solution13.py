#3. Centered Pyramid Pattern
# Problem: Print a centered pyramid pattern of stars for n rows, using spaces to align the stars in the middle.
# Expected Output (for n = 4):

#     *
#    * *
#   * * *
#  * * * *

n=int(input("Enter number of rows:"))
for i in range(1,n+1):
    print(" " * (n-i),end=" ")  
    print("* "*i)   