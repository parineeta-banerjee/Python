# Transportation Mode Selection
 
# Q.6 Choose a mode of transportation based on the distance (e.g., <3 km: Walk, 3-15 km: Bike, >15 km: Car).

distance=float(input("Enter the distance in kilometers:"))

if distance<3:
    print("You can walk.")
elif distance>=3 and distance<=15:
    print("you can ride a bike.")
elif distance>15:
    print("you can drive a car.")
else:
    print("Invalid distance.")            

