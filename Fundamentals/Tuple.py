#tuple - not changing data - immutable 
days=('mon','tue','wed','thur','sat','sun')
print(days)

print(days[0]) # read possible

# days[1]='right' #not possible

x=(10)
print(type(x)) #int not tuple 

#for tuple use this 
x=(10,) #tuple
print(type(x))


#so can access but can't modify

#can do for loop
t=(1,2,2,2,3,4)
for i in t:
    print(i)

#count method
print(t.count(2))

#position find 
print(t.index(1))

#len
print(len(t))