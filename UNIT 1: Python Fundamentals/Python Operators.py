           
         #Practice Set: Python Operators

#Arithmetic Operators

# What will print(15 / 4) output?
import code
from xmlrpc.client import Boolean


print(15 / 4)  #output=3.75

# What will print(15 // 4) output?
print(15 // 4)  #output=3

# Identify the operator used in the expression 10 % 3 and state what it returns.
print(10 % 3)  #output=1

# Find the result of 2 ** 5.
print(2 ** 5)  #output=32

# Write a program that takes two numbers as input and prints their sum, difference, product, and quotient.
a=int(input("Enter first number: "))
b=int(input("Enter second number: "))
print("Sum:", a + b)   
print("Difference:", a - b)
print("Product:", a * b)
print("Quotient:", a / b)



#Assignment Operators

# What is the value of x after the following code runs?
x = 10
x += 5
x *= 2
print(x)  #output=30

# Rewrite a = a - 4 using a shorthand assignment operator.
a -= 4


# What is the output of the following code?
y = 20
y //= 3
print(y)  #output=6

# Identify the operator used in count **= 2 and explain what it does.
#Exponent and Assign . This operator is used to raise the value of the variable count to the power of 2 and assign the result back to count.

# A variable total starts at 0. Using += four times (once for each number), add 5, 10, 15, and 20 to total one line at a time, and print the final value.
total = 0
total += 5
total += 10
total += 15
total += 20
print(total)  #output=50


#Comparison Operators

# What will print(10 != 10) output?
print(10 != 10)  #output=False

# Find the result of 7 <= 7.
print(7 <= 7)  #output=True

# Identify the operator that checks whether two values are NOT equal.
# The operator != checks whether two values are NOT equal.

# What is the output of the following code?
a = 5
b = 8
print(a > b) # Output: False

# Write a program that takes a number as input and prints the result of comparing it with 100 using >, <, and == (three separate print statements).
number = int(input("Enter a number: "))
print(number > 100)
print(number < 100)
print(number == 100)


#Logical Operators

# What will print(True and False) output?
print(True and False)  #output=False

# Find the result of (5 > 2) or (3 > 10).
print((5 > 2) or (3 > 10))  #output=True

# Identify the operator that reverses a Boolean value.
# The operator not reverses a Boolean value.

# What is the output of the following code?
age = 20
has_license = False
print(age >= 18 and has_license)  # Output: False

#A number is stored in a variable num = 25. Write a single expression using logical operators that checks whether num is between 10 and 50 (inclusive), and print the result.
num = 25
print(10 < num < 50)  # Output: True


#Identity Operators

#What is the difference between == and is? Explain in one or two lines.
# "==" operator checks whether values of two variables are equal or not, while the other operator "is" checks whether two variables refers to the same object in memory or not.

# What will the following code print?
x = None
y = None
print(x is y)  #output=True

# Identify The operator is checks whether two variables refer to the same object in memory.
#The operator "is" checks weather two variables refer to the same object in memory.

# What is the output of the following code?
x = None
print(x is None) #output=True

#Write a short program using is to check whether a variable is None.
x=None
if x is None:
    print("x is None")


#Membership Operators

# What will print("e" in "hello") output?
print("e" in "hello")  #output=True

# Find the result of "z" not in "hello world".
print("z" not in "hello world")  #output=True

# Identify the operator used to check whether a value is absent from a sequence.
# The operator "not in" is used to check whether a value is absent from a sequence.

# What is the output of the following code?
word = "orange"
print("g" in word)  #output=True
# Write a program that takes a word as input from the user and checks whether it contains the letter a, printing the result.
user_word = input("Enter a word: ")
print("a" in user_word)


