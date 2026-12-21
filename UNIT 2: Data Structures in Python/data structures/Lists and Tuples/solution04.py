# 4. Tuple Immutability

# Problem: Create a tuple of 4 city names and try modifying one of the values; observe and explain the error.

# simple method with error

cities=("kolkata","delhi","mumbai","chennai")

print(cities)

cities[1]="pune"

print(cities)

# so this code will generate a typeerror because a tuple is immutable its values cannot be change after creation. now for change a value we have to convert tuple into a list, modify it and reonvert in its og form if needed. 

# code withou error and takin input from user

cities=tuple(input("Enter 4 city names:").split(","))

print(cities)

cities=list(cities)
cities[1]=input("enter a new city name:")

cities=tuple(cities)
print("updated tuple:",cities)
