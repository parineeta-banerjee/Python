# LEAP YEAR CHECKER

#Q.9 Determine if a year is a leap year. (Leap years are divisible by 4, but not by 100 unless also divisible by 400).

Year=int(input("Entera year:"))

#year=2024

if (Year%400==0 or (Year%4==0 and Year%100!=0)):
    
    print("Leap year")
else:

 print("Not a leap year")    
