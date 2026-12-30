import csv 

students = []

with open ("students.csv") as f : 
    reader = csv.reader(f) 
    for name in type : 
        students.append({"name" : name , "type" : type})

for student in students: 
    print(f"{student['name']} is an {student['type']}")