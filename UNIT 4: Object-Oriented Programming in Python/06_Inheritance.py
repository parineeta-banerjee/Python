# class Parent: # base class or parent class
#     def __init__(self,eye_color,hair_color):
#         self.eye_color=eye_color
#         self.hair_color=hair_color

# class Child(Parent):#derived or child class 
#     def __init__(self,eye_color,hair_color,height):
#         super().__init__(eye_color,hair_color)
#         self.height=height

# parent_01=Parent("brown","black")
# child_01=Child("blue","black","5.9")
# # print(parent_01.hair_color)
# # print(parent_01.eye_color)
# print(child_01.hair_color)
# print(child_01.height)
# print(child_01.eye_color)
# # print(parent_01.height) # attribute error


# Multilevel
class GrandParents:
    def home(self):
        print("I am having House")
class Parents(GrandParents):
    def Car(self):
        print("I am having a Car")
class Child(Parents):
    def Bike(self):
        print("I am having a bike")

# Avir=Child()
# ashit=Parents()
# ashit.home()
# ashit.car()
# Avir.home()

# Hierarchial Inheritance

class Car():
    def show(self):
        print("I am car bcoz I look like a car")
class Verna(Car):
    pass
class Swift(Car):
    pass

# verna_2023=Verna()
# verna_2023.show()


class Father:
    def skill_Father(self):
        print("Scolding")
class Mother:
    def skill_Mother(self):
        print("cooking")
class Me(Father,Mother):
    pass

Avir=Me()
Avir.skill_Father()
Avir.skill_Mother()

