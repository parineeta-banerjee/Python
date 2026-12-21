#14. Number Triangle Pattern
# Problem: Print a number triangle for n rows, where each row prints numbers from 1 up to the row number.
# Expected Output (for n = 4):

# 1
# 1 2
# 1 2 3
# 1 2 3 4

n=int(input("Enter number of rows:"))
for i in range(1,n+1):
    for j in range(1,i+1):
        print(j,end=" ")
    print()    