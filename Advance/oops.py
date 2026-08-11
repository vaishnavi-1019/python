#student 1 data 
s1_name='aman'
s1_marks=89
s1_attendance=90

#student 2 data 
s2_name='titu'
s2_marks=54
s2_attendance=90

#function to calculate grade 
def calculateGrade(marks):
    if marks>=90:
        print('A')
    elif marks>=60:
        print("B")
    elif marks>=40:
        print("C")
    else:
        print("Fail")

#update marks 
def update_marks(old_mark,new_mark):
    return new_mark

#student display
print(s1_name)
print(s1_marks)
print(calculateGrade(s1_marks))
print(s1_attendance)
print()

print(s2_name)
print(s2_marks)
print(calculateGrade(s2_marks))
print(s2_attendance)
print()

s1_marks=update_marks(s1_marks,99)
print("after update:")
print(s1_name)
print(s1_marks)
print(calculateGrade(s1_marks))
print(s1_attendance)
print()

'''there is no protection anyone can update the marks 
no scalability 
function don't belong to anyone it is like open without any structure 
repetative code 
debug hard 
adding feature is hard 
it is called procedural programming approach 
data is floating/scatterd evrywhere 

#------------------------------------------------------------------------
but after oops data grouped together 
no one can change data access is restricted 
scalable 
give structure to code 

oops make the code understable 

what is oop-organizing code like real world '''

#--------------------------------------------------------------------------

""" class object init method
defining class - blueprint 
object - real instance that we create from class
for storing data we use __init__ it will automatically call when object created 
self means current object
each object have their own copy 
creating function inside a class is called method """

class Student:
    def __init__(self,name,marks,attendance):
        self.name=name
        self.marks=marks
        self.attendance=attendance

    def calculate_grade(self):
        if self.marks>=90:
            return 'A'
        elif self.marks>=75:
            return 'B'
        else:
            return 'C'
        
s1=Student('rohit',80,90)
print(s1.name)
print(s1.calculate_grade())

s2=Student('ram',65,67)
print(s2.name)
print(s2.calculate_grade())

'''
instance var are using init and self - diff copy 
class var - outside init - same / common value 
 '''

#------------------------------------------------------------------------

"""encapsulation  -  data & method should be bound inside a class 
              -   no direct access to our data 
              - for edit and update create methods to do that 

modifiers
 public - self.balance -> accsseable to everywhere in code 
private - self.__balance -> private hard to access 
protected - self._balance -> don't touch untill you dont need it""" 

class BankAccount:
    def __init__(self,name,balance):
        self.name=name
        self.__balance=balance #private variable 
    def deposit(self,amount):
        if amount>0:
            self.__balance+=amount
    def withdraw(self,amount):
        if 0<amount <=self.__balance:
            self.__balance-=amount
        else:
            print("invalid amount for withdraw !")
    def get_balance(self):
        return self.__balance

acc1=BankAccount('pappu',10000)
# print(acc1.balance) # internally become this BankAccount__balance 

print('1st :',acc1.get_balance())
acc1.deposit(5000)
acc1.__balnce=300000 #not gonna work 
print('2nd after deposit:',acc1.get_balance())
acc1.withdraw(2000)
print('3rd after withdraw:',acc1.get_balance())

#--------------------------------------------------------------------------
'''
inheritance  - child classes can use parent class's methods and data by inheting parent class
'''

#parent 
class Payment:
    def __init__(self,amount):
        self.amount=amount
    def pay(self):
        print('processing payment of :',self.amount)

#child 
class CreditCardPayment(Payment):
    pass

#child
class UPIPayment(Payment):
    pass

p1=CreditCardPayment(500)
p1.pay()

p2=UPIPayment(1000)
p2.pay()


'''
polymorphism -  same method but different behaviour 
'''

class Payment:
    def __init__(self,amount):
        self.amount=amount
    def pay(self):
        print('processing payment of :',self.amount)

#child 
class CreditCardPayment(Payment):
    def pay(self):
        print('credit card payment of :',self.amount,"with 2% fee")

#child
class UPIPayment(Payment):
    def pay(self):
        print('upi payment of:',self.amount,'with no fee')

p1=CreditCardPayment(500)
p1.pay()

p2=UPIPayment(1000)
p2.pay()

#--------------------------------------------------------------------------
'''
abstraction 

'''