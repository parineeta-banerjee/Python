# info={1,2,3,4,5}
# print(info)
# info={}
# print(type(info))
# info=set()
# print(type(info))
# info={1,2,3,3,2,"avir",26.7,}
# print(info)
# print(info[0])
# marks=[{"name":"avir"},34,56,43]
# marks=[23,34,56,43]
# score=(23,34,56,43)
# name="vikas"
# # info.add(marks)
# info.add(name)
# info.update(marks)
# info.add(score)
# print(info.pop())
# info.clear()
# print(info)
# info.discard(99)
# print(info)1
# info={1,2,3,3,2,"avir",26.7,{1,2,3,4,}} itll raise an error 
# print(info)
A = {1, 2, 3, 4}
B = {3, 4, 5, 6}

# print(A | B)      # {1, 2, 3, 4, 5, 6}    Union
# print(A & B)      # {3, 4}                Intersection
# print(A - B)      # {1, 2}                Difference (A - B)
# print(B - A)      # {5, 6}                Difference (B - A)
# print(A ^ B)      # {1, 2, 5, 6}          Symmetric Difference

# print(A.union(B))                   # {1, 2, 3, 4, 5, 6}
# print(A.intersection(B))            # {3, 4}
# print(A.difference(B))              # {1, 2}
# print(A.symmetric_difference(B))  