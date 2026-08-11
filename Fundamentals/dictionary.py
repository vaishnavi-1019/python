# dictionary means we are labeling our values 

stu={
    'name':'vishu',
    'age':19,
    'maths':90
}
print(stu)

#key will be unique - 
#and values can repeat - alll datype store

stu={
    'name':['vishu','janvi','hasti'],
    'age':[19,20,21],
    'maths':[90,45,88]
}
print(stu)

#empty dic
d={}
print(type(d))

#access data 
stu['grade'] = ['a','b','c']
print(stu)

#no index in dictionary 

print(stu['age'])

#existing values update
stu['grade']=['d','e','f']
print(stu)

#crud create read update delete 
student={}

student['id']=101
student['name']='pavan'
student['age']=19
student['marks']=300

print(student)

#one time multiple add - update
student.update({
    'city':'delhi',
    'grade':'A'
}
)

# access - using key 
print(student['name'])

#if not present key than key error 
# print(student['phone'])

#for keys print
print(student.keys())

print(student.values())

print(student.items())

#using loop
for key,value in student.items():
    print(key,'-->',value)

#update value 
student['id']=102
print(student)

student.update({
    'id':103
})
print(student)

#delete

del student['age']
print(student)

#if key not present error 

#safe side 
student.pop('name',None)
print(student)