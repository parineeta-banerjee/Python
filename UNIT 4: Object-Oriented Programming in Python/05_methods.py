# class Bank:
#     count=0 #class variable
#     def __init__(self,owner,balance):
#         self.owner=owner
#         self.balance=balance
#         Bank.count+=1
#     @classmethod
#     def custom_count(self):
#         return Bank.count
#     def deposit_amount(self,amount): #Instance method
#         self.balance+=amount
#         print(f"amount {amount} deposited in {self.owner}")
#     def withdraw(self,amount):
#         if amount>self.balance:
#             print("insufficient balance")
#         else:
#             self.balance-=amount
#             print(f"current balance is {self.balance}")
    

# customer_01=Bank("avir",5000)
# customer_02=Bank("vir",5000)
# customer_03=Bank("air",5000)
# customer_04=Bank("avi",5000)
# print(Bank.custom_count())
# # print(customer_01.owner)
# # print(customer_01.balance)
# # customer_01.deposit_amount(1000)
# # print(customer_01.balance)
# # customer_01.withdraw(3000)
# # print(customer_01.balance)


class Math:
    @staticmethod
    def is_even(n):
        if n%2==0:
            return True
        else:
            return False
    @staticmethod
    def double(n):
        return n*2
print(Math.is_even(6))
print(Math.double(6))
