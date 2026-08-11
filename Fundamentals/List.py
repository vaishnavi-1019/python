#list - mutable
ages=[23,43,23,1,4]

#sum function
li=[1,2,3,4,5]
print(sum(li))

#without sum function
total=0
for i in li:
    total+=i
print(total)


#whatever you wanna store can store 

#empty list
empty_li=[]

#indexing 
my_list=[10,20,30,40,50]
print(my_list[2])

#searching code
li=[0]*10
found=False
for i in range(10):
    li[i]=int(input("Enter element:"))
target=int(input("Enter target element:"))
for i in range(10):
    if target==li[i]:
        found=True
        print("element found on index",i)
        break
if found==False:
    print("Element not found!!")

#slicing
li=[1,2,3,4]
print(li[::-1])

#methods - action based on something for particular operation

#append () -  already existing list we add element - at ending add like only one object not iterting
my_list=[2,3,4]
print('before :',my_list)
my_list.append(6)
print('after : ',my_list)
v=[1,2,3,4]
my_list.append(v)
print(my_list)

#extend - add but as iterating not as a single object
a=[1,2,3]
a.extend([4,5,6])
print(a)

#the string also iteratable 
a.extend('hello') # each char will add in a
print(a)

#insert - at specific position add items 
nums=[1,2,3,4]
nums.insert(100,50)
print(nums)

#remove - removing element by value 
names=['aman','naman','raman']
names.remove('naman')
print(names)

#pop - removing + use  by passing index if not passing index than it will take last as default 
m=[10,20,30,40]
x=m.pop(2)
print(x)
print(m)

#sort 
marks=[12,434,23,54,76,88,1,5,99,45,121,44]
marks.sort()
print(marks)

#not can done with string + numeric choose only one type 

#string sort 
st=['aman','bina','kena','diya','lesa']
st.sort()
print(st)

#count 
c=[1,2,3,211,3,1,2,3,1,4,2,3,5]
print(c.count(2))

#if not found 0

#deep copy & shallow copy concept
''' variable don't store values but it stores reference where the value in memory stored'''

a=[10,20,30]
b=a
b.append(40)
print(a)
print(b)
#here list is only one and we are assigning it name so while appending on b we automatically appending on a


y=[1,2,3]
x=y.copy()
x.append(4)
print(x)
print(y)
# just copy so not append in y just append in x 

p=[1,2,[3,4]]
q=p.copy()
q[2].append(5)
print(q)
print(p)
#shallow copy mean [3,4] are sharable to both

# deep copy- independent 
import copy
p=[1,2,[3,4]]
q=copy.deepcopy(p)

q[2].append(5) #only to q append 
print(p)
print(q)