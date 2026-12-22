class employee:
    # def __init__(self): #default constructor
    #     print("Yes I am a Constructor")
    # def __init__(self,name):
    #     self.name=name
    #     print("Yes I am a Parameterized Constructor")

    def __init__(self,name,salary=None):
        self.name=name
        if salary!=None:
            self.salary=salary

    def working(self):
        print(f"{self.name}is working")

    def greet(self):
        print("hello")

    # def __del__(self):
    #     print("object deleted")


employe_01=employee("avir")
employe_02=employee("avir")
# del employe_01 #obj deleted
employe_01.working()
employe_01.greet()
employe_02.working()
print(isinstance(employe_01,employee))
print(hasattr(employe_01,"score"))
print(employe_01.name)
print(employe_01.__dict__)

