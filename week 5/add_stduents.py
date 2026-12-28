student=["shalom", "munachi", "david"]
stuent_score=[65, 24, 32]
#list can hold different data types.
#len can also work on list as well.
print(student[0])
print(len(student))
student[0]="mayback"
print(student)
student.append("shalom")
print(student)
#practice
 
 #this program adds students name
students=[]
for number in range(1,4):
    students_name= input (f" Enter Name Of Students {number}:")
    students.append(students_name)
print()
print("Registered Students:")

for students in students:
    print(students)