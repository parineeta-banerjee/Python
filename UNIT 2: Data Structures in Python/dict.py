# marks={
#     "azure":[0,2,1],
#     "webdev":[2,3,5],
#     "python":[0,0,6],
#     "group":{
#         "leetcode":200,
#         "hackerrank":150
#     }
# }
# print(marks)

student={
    "name":"Avir",
    "roll no.":34,
    "subjects":["python","azure","webtech"],
    "topics":("css","dict","app service"),
    "addres":{
        1:"Ghana",
        2:"Khamaria",
        3:"Jabalpur"
    },
    "isgoodperson":False,
    "cgpa":9.8
}

# student["isgoodperson"]=True
# print(student.get("semester"))
# print("After error")
# student.popitem()
# print(student.keys()) 
# print(student.values())
# for key in student:
#     print(key)

for key,value in student.items():
    print(key,":",value)