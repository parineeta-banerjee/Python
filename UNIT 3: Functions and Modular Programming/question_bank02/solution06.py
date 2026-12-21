# 6. Greeting with a Name Parameter
# Problem: Write a function that takes a name as a parameter and prints a personalized greeting.

def greet(name):
    print(f"Hello, {name}! Welcome.")


user_name = input("Enter your name: ")
greet(user_name)