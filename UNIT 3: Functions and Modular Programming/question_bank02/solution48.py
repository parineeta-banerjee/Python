#   48. Sum of First N Natural Numbers Using Recursion
# Problem: Write a recursive function that returns the sum of the first n natural numbers.


def sum(n):
   if n==0:
      return 0
   else:
      return n+sum(n-1)
print(sum(5))




    