# Fruit Ripeness Checker

# Q.4 Determine if a fruit is ripe, overripe, or unripe based on its color. (e.g., Banana: Green - Unripe, Yellow - Ripe, Brown - Overripe)


fruit=input("Enter the name of the fruit (Banana, Mango, Apple):")

colour=input("Enter the color of the fruit (Green, Yellow, Brown):")

if colour=="Green":
     print("The fruit is unripe.")
elif colour=="Yellow":
        print("The fruit is ripe.")
elif colour=="Brown":
     print("The fruit is overripe.")
else:
     print("Invalid colour.") 



       

fruit="Banana"
color="Green"
if fruit=="Banana":
    if color=="Green":
        print("unripe")
    elif color=="Yellow":
        print("ripe")
    else:
        print("overripe")
else:
    print("Invalid fruit")                 