#PET FOOD RECOMENDATION

#Q.10 Recommend a type of pet food based on the pet's species and age. (e.g., Dog: <2 years - Puppy food, Cat: >5 years - Senior cat food).

Pet=input("Enter Pet Name (Dog,Cat):")
age=int(input("Enter pet age:"))

if Pet == "Dog":
    if age < 2 :
        print("puppy food")
    else:
        print("Adult dog food")   

elif Pet == "Cat" :
    if age < 1: 
        print("Adult dog food")
    elif age < 7:
        print("Adult cat food") 
    else:
        print("Senior cat food") 

else:
    print("Invalid species")
    




