# Coffee Customization 

# Q.7 Customize a coffee order: "Small", "Medium", or "Large" with an option for "Extra shot" of espresso.

#orderSize - camelcase

order_size=input("Enter coffee size (Small, Medium, Large): ")
extra_shot=input("(Yes/No): ")

if extra_shot=="Yes":
    print(f"Coffee size is{order_size} with Extra shot")
else:
    print(f"Coffee size is{order_size}")



    

