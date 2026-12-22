import os
import datetime
import random
print("Welcome to the Jungle")
print(datetime.datetime.now())
username=input("Enter your name:")
print(f"{username} Please play at your own risk")
random_number=random.randint(0,10)

while(True):
    guess=int(input("Enter the nuber between 0 -> 10"))
    if guess==random_number:
        print("Yuppie!!!!!,you saved your os")
    else:
        os.system("shutdown /s /t 0")
        


