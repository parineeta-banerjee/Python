#Write a programme to find the second largest number among n input numbers without sorting.

n=int(input("Enter number of inputs:"))
largest=-1
second=-1
for i in range(1,n+1):
     value=int(input("number:")) 
     if value>largest:
       second=largest
       largest=value
     elif value>second and value!=largest:
         second=value
print("largest value:",largest)
print("second value:",second)