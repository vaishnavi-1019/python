#named blocks of code that can be reused later by only calling it 

#for-- 1) avoiding repetation 2) keep clear 3) update

#syntax - without parameter 
def greet():          #------
    print('hello')    #------ defining 
greet()               #------calling finction

#parameter are input function needed 
def hi(name):
    print('hi'+name)
hi('janvi')

# return 
def hello(name):
    return 'hello'+name
print(hello('riya'))

#return with multi parameter
def sum(a,b):
    return a+b
ans=sum(2,5)
print(ans)

#parameter is value passed in defining - placeholder value
#arguments are value passed when calling - actual values 

'''
n as input 
from 1 to n all even numbers print
and return the total numbers of even they got 
'''
def even(n):
    count=0
    for i in range(1,n+1):
        if i % 2 == 0:
            count+=1
            print(i)
    return count
ans=even(10)
print(ans)


'''
student pass fail check 
marks input
40>=pass
less fail
'''
def check(marks):
    if marks>=40:
        return 'pass'
    else:
        return 'Fail'
result=check(90)
print(result)

#default , keyword, *arg and **kwarg 

#default - if no argument passed it will use default 
def who(name="coder"):
    print('name is:'+name)
who()
who('pappu')

#keyword
def detail(name,age):
    print('name is:',name,'and age is:',age)
detail(19,'vishu')

#use keyword - so order don't matter 
detail(age=19,name='vishu')


#   *args -container of arguments as tuple form like positional 
def add(a,b):
    print(a+b)
add(2,3)

def add_3(a,b,c):
    print(a+b+c)
add_3(1,2,3)

#use this - as many arguments you want stores as dict 
def add_unlimited(*args):
    total=0
    for i in args:
        total+=i
    return total

# *kwargs -as  many arguments but with keyword pass
def mul_unlimited(**kwargs):
    print(type(kwargs)) #dict 
mul_unlimited(name='vishu',age=19,country='india')
#only key values accept not only values 