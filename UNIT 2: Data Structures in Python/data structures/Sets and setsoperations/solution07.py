# 7. Safe Removal with discard()
# Problem: Given a set, remove a specific element using discard() and show that no error occurs even if the element is absent.

numbers = {10, 20, 30}

numbers.discard(20)
print(numbers)

numbers.discard(100)   # element nahi hai, phir bhi error nahi aayega
print(numbers)