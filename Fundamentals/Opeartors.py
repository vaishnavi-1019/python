#symbols to perform operation on stored data 

# 1) airthmetic operation for calculating 
a=2
b=3

print(a+b)
print(a-b)
print(a*b)
print(a/b) #decimal divide 
print(a//b) #floor division
print(a%b) #reminder
print(a**b) #exponential 

#with string 
print('hi'+ 'yarr')
print('hi'*3)

#simple interest calc
print("------------interest calc---------------")
p=int(input("Enter principle:"))
rate=int(input("Enter interest rate:"))
time=int(input("Enter time (year):"))
result=(p * rate * time)/100
print("Interest :-------",result)

#total bill amount calc
print("-----------Total bill amount with gst-----------")
price=int(input("Enter price of product:"))
q=int(input("Enter quantity of prooducts:"))
total_price = (price * q) 
gst=total_price * 18/100
total_bill=total_price+gst
print("bill :----",total_bill)



# 2) comparison operator to decide 

print("Equal to:",a==b)
print("not Equal to:",a!=b)
print("greater than :",a>b)
print("greater than or equal to:",a>=b)
print("lesser than:",a<b)
print("lesser than or equal to:",a<=b)

#example for decision
print('--------decision example-------------')
current=int(input("Enter current balance:"))
balance=5000
print(current>balance)


# 3) logical multiple conditions true 
#and or not 

#And - all conditions must be true for and 
print((10>5) and (50<100) and (1==1)) #true 
print((10>5) and (50<100) and (1==10)) #false

print("----------exrcise-----------")
age=int(input("Enter your age:"))
has_id=True
print(age>=18 and has_id==True)

#or - at least one condition should be true 
print((10>5) or (3<0)) #true
print((10<7) or (3<0)) #false

marks=int(input("Enter marks:"))
print(marks>=40 or marks>=35)

# not -reverse 
print(not(True))
print(not(False))

# 4) assignment  operator 
# = , -= , += ,*= , /=, %=

age=25 #single assignment 
age+=1 #plus equal to 
age-=2 #minus equal to 
age*=3 #multi equal to 
age/=4 #divide equal to
age%=2 #modulo equal to 
age**=3 #expo equal to
print(age)




# 5) membership operator 
#in and not in 

li = ['aman','chaman','rahul']
print('aman' in li)

allow_user=['admin','manager','staff']
user=input("Enter your role:")
print(user in allow_user)

blocked_user=['u1','u2']
user_id=input("Enter user id:")
print(user_id not in blocked_user)

message='hi i love python'
print('python' in message)
print('java'in message)



# 6) identity opertor 
# is is not 

a=10
b=10
print(a is b) #true

a=10.6353453353
b=10
print(a is b) # false

a=10.94856945
b=a
print(a is b) #true

a=10.6353453353
b=10
print(a is not b) # false 