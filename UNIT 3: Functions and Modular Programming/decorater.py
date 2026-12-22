# def isLoggedIN(func):
#     # if Logged:
#         print("I am a decorator and I did some work")
#         return func()
#         # result=func() # -> "showing dashboard"
#         # print(result)
#         # return func()
# @isLoggedIN
# def show_dashboard():
#     return "showing dashboard"

# # user_status=True
# user_status=True

# # result=isLoggedIN(user_status,show_dashboard)
# # isLoggedIN(user_status,show_dashboard)

# # print(result)

# show_dashboard()



def isLoggedIN(func):#decorator
    def wrapper():
        print("After the function runs")
        func()
        print("Before the function runs")
    return wrapper

@isLoggedIN
def show_dashboard():
    print("showing dashboard")

result=show_dashboard()
print(result)