#15. Floyd's Triangle
# Problem: Print Floyd's Triangle for n rows, where numbers increase continuously across rows without resetting.
# Expected Output (for n = 4):

# 1
# 2 3
# 4 5 6
# 7 8 9 10

n=int(input("Enter number of rows:"))
num=1
for i in range(1,n+1):
    for j in range(i):
        print(num,end=" ")
        num=num+1
    print()    
