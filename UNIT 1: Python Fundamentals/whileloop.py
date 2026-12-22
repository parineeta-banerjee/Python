# While loop
# n=10
#q.1
# i=0
# while i<n:
#     print(i)
#      i=i+1 # ctrl+c infinite while loop ko stop karne ke liye
#q.2
# n=10

# i=10
# while i>=0:
#     print(i)
#     i-=1

# n=1440
# sum=0
# while n>0:
#     digit=n%10
#     sum+=digit
#     n//=10
# print("Sum of number in a digit are:",sum)

#Q.1
# n=int(input("Enter a number:"))
# digit_count=0
# while n>0:
#     n//=10
#     digit_count=digit_count+1
# print("Total no. of digits in a given number is",digit_count)

#Q.3
# n=int(input("Enter a number:"))
# rev=0

# while n>0:
#     digit=n%10
#     rev=digit*10+digit
#     print(rev,end="") 
#     n=n//10
# print()    

#Q.4

# n=int(input("Enter a number:"))
# original=n
# is_palindrome=True
# rev=0
# while n>0:
#     digit=n%10
#     rev=rev*10+digit
#     n=n//10
# if original!=rev:
#     is_palindrome=False
# if is_palindrome:
#     print("Palindrome")
# else:
#     print("not palindrome")

#Q.5. 

# n=int(input("Enter a number:"))
# i=1
# while i<=n:
#     if n%i==0:
#         print(f"{i} is the factor of {n}")
#     i+=1
# print()

#Q.6

# n=int(input("Enter a number"))
# largest=-1
# while n>0:
#     digit=n%10
#     if digit>=largest:
#         largest=digit
#     n=n//10
# print(largest)    

#Q.7

# n=int(input("Enter a number:"))
# smallest=n
# while n>0:
#     digit=n%10
#     if digit<=smallest:
#         smallest=digit
#     n=n//10
# print(smallest)

#Q.9

n=int(input("Enter a number:"))
largest=-1
while n>0:
    digit=n%10
    if digit>=largest:
        largest=digit
    n=n//10
print(largest)
smallest=9
while n>0:
    digit=n%10
    if digit<=smallest:
        smallest=digit
    n=n//10
print(smallest)






