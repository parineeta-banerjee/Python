# HIGHER ORDER FUNCTION


def sum(func,a,b):
    func()
    return a+b

def greet():
    print("heloo!!")

def clac(myfunc,func2,val1,val2):
    return myfunc(func2,val1,val2)

print(clac(sum,greet,4,9))