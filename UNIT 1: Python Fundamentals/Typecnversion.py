# type Conversion - > changing datatype
# two type 
# 1 Implicit Type Conversion 

a=5
b=7.5
sum=a+b
print(sum) # 12.5 
print(type(sum))

# 2 Explicit Type Conversion (Type Casting) .

# example
val1=input("Enter first value :")  #5
val2=input("Enter second value :") #5
# sum2=val1+val2                     
sum2=int(val1)+int(val2)                     
print(sum2)                        #55
# print(type(sum2))# str
print(type(sum2))# int

# example
val3=int(input("Enter first value :"))  #5
val4=int(input("Enter second value :")) #5

sum3=val3+val4
print(sum3)
print(type(sum3))

#example
Temp=5.6
temp=int(Temp)
print(type(temp))

#eample
score="15"
Score=int(score)
print(type(Score))

#example
temprature="15.6"
Temprature=float(temprature)
print(Temprature)



#TYPE CONVERSION


#Implicit type conversion (type casting)
x = 10          # int
y = 3.6        # float
z = x + y      #  int is automatically converted to float
print(z)        # 13.6
print(type(z))  # <class 'float'>

#Explicit type conversion (type casting)

#1. string to int
a="10"
b=int(a)        # converting string to int
print(b+5)      # 15

#2. int to string
x=10
y=str(x)        # converting int to string
print(y+" is a number")  # 10 is a number

# String to float
p = "3.14"
q = float(p)
print(q)          # 3.14

# Float to int (decimal part is truncated, not rounded)
n = 9.8
m = int(n)
print(m)           # 9

# Int to bool
print(bool(0))      # False
print(bool(5))      # True
print(bool(""))     # False (empty string is falsy)
print(bool("hi"))   # True




