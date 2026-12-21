# Sum of N Natural Numbers

# Q.5 Find the sum of the first n natural numbers.

# n = int(input("Enter a no.="))
# total = 0
# for i in range(1,n+1):
#     total=total+i
#     print(f"the sum of {n} natural number is",{total})


n=int(input("Enter a number:"))
result=0//-1
for i in range(1,n+1):
    result=result+i
print(f"Result in {i} iteration is {result}")
