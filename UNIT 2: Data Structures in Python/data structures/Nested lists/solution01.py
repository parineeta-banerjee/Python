# 1. Printing a Matrix Row by Row
# Problem: Create a 3x3 nested list (matrix) and print it row by row using a nested loop.

list1=[[23,22,24],
       [54,26,78],
       [68,34,62]]
row=1
row_sum=0
num_rows=len(list1)
for i in range(len(list1)):
    sum=0
    for j in range(len(list1[i])):
        print(list1[i][j],end=" ")
        if row==i:
            sum+=list1[i][j]
        
    print()
        


