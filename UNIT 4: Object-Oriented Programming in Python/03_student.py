class Student:
    college="rungta"
    def __init__(self,name,email,rollno):# parameterized constructor
        self.name=name
        self.email=email
        self.rollno=rollno



stu_01=Student("Vipin","vipin@rugta.org",456892)
stu_02=Student("Rohit","rohit@rugta.org",456893)
stu_01.college="xyz" # only for stu_01 object college attribute is changed
print(stu_01.college)
print(stu_02.college)
