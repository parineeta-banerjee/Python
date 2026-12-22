# def display_info():
#     print("Course: Python Programming")
#     print("Semester: 1")
#     print("Topic: Functions")

# display_info()

# def say_hello():
#     print("Hello")

# result = say_hello()
# print(result)    # None

# def calculate_price(item, price, discount=0, tax=5):
#     final_price = price - discount + (price * tax / 100)
#     print(f"{item}: Final Price = {final_price}")

# calculate_price("Book", 200)                 # uses default discount and tax
# calculate_price("Pen", 50, 5)                 # custom discount, default tax
# calculate_price("Bag", 1000, 100, 12)          # all custom values

# def student_info(name, age, course="Python"):
#     print(f"Name: {name}, Age: {age}, Course: {course}")

# student_info(name="Ravi", age=20)
# student_info(age=22, name="Priya", course="Java")   # order does not matter with keyword arguments

counter = 0

def increment_wrong():
    counter = counter + 1    # UnboundLocalError: counter treated as local, but used before assignment

def increment_correct():
    global counter
    counter = counter + 1    # now refers to the global variable

increment_correct()
increment_correct()
print(counter)    # 

def outer_function():
    count = 0

    def inner_function():
        nonlocal count
        count += 1
        print("Count:", count)

    inner_function()
    inner_function()
    inner_function()

outer_function()
# Count: 1
# Count: 2
# Count: 3

def add(a, b):
    """Returns the sum of two numbers a and b."""
    return a + b
print(add.__doc__)
print(add(5,3))

def greet():
    print("Hello!")

say_hello = greet    # no parentheses, just referencing the function
say_hello()            # Hello!