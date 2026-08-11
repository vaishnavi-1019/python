# 1) list comprehension

#beginner solution
li=[1,2,3]
# squares=[]
# for i in li:
#     square=i*i
#     squares.append(square)
# print(squares)

#short way to do this is list comprehension
squares  = [i*i for i in li]
print(squares)

#condition with comp
my_list=[1,2,3,4,5,6,7,8,9,10]
even = [i for i in my_list if i % 2 == 0]
print(even)

#else 
evens = ["even" if i % 2==0 else "odd" for i in my_list]
print(evens)

#string uppercase 
names=['ram','shyam','ghanshyam']
result=[i.upper() for i in names ]
print(result)

#use when small code and you wanna create new list 



# 2 ) enumerate function :-
names=['aman','neha','ravi']

#while printing i want to print names index also 
print(names)

for index,name in enumerate(names):
    print(index,name)

#start with 1 index not 0
for index,name in enumerate(names,start=1):
    print(index,name)



# 3 ) zip :-
names=['aman','neha','ravi']
marks=[80,90,70]

#i want to run loop on both list 
for name,mark in zip(names,marks):
    print(name,mark)

#use zip when you k that list are relatable 

# 4 ) unzip :-
#just a concept to took paired data and return it individually 

data =[('aman',80),('neha',90),('ravi',70)]
names,marks = zip(*data)
print(names)
print(marks)