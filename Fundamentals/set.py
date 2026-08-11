# set - unique values, unorder , muttable
emails={
    'vishu@gmail.com',
    'pihu@gmail.com',
    'tulsi@gmail.com',
    'tulsi@gmail.com',
    'rinku@gmail.com',
    'poonam@gmail.com'
}
print(emails)

#right way
n=[1,2,1,1,2,3,4] #list no matter can use tuple 
s=set(n)
print(s) #set 
print(type(s))

#but in set we can't store list and dictionary cause it should be unchangeable

#see valid are
s={1,'A',(1,2,3),(4,5,6)}

#not valid 
# s={[1,2,3],[4,5,6]} #error


#operations on set 
s={1,2,3}

#add
s.add(4)
print(s)

#remove &  discard
s.remove(3)
print(s)

s.discard(1) #safe than remove
print(s)

# combine - union
m={1,2,3}
n={4,5,6}
print(m.union(n))

#common - intersection
print(m.intersection(n))

#extra difference
print(m-n) # that are not in n but in m
print(n-m) # that are in n not in m 

#frozen set 
#set but that are not going to change it will be immutable 

fs=frozenset([1,2,3])
# fs.add(4) not possible 

