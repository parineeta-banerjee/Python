import math

def circle(r):
    area=math.pi*r*r
    circumference=2*math.pi*r
    return area,circumference

a,c=circle(1)

print("Area:",a)
print("Circumference:",c)