#data -> raw informations to work on later 

#datatype is exist cause we can know which type of operation we should perform on that data 

# 1) numeric datatype 
#int - whole numbers 
#float - decimal numbers 
#complex - 2j+3

age=34 #int 
weight=40.2 #float

# 2) string - text  '' or "" 
name='vishu'
city='nagapur'
message='hello'
ch='a'
print(name,city,message)
#if not used '' for string than it will treat as var & give error 

# 3) Boolean -conditions
#True or False 
is_learn=True
is_not_learn=False


# 4) None - no value 
result=None 
#when values are not assigned currently 

#type function to check datatype 
x=10
print(type(x))
print(type(result))
print(type(is_learn))

#dynamically typed lang
#dynamically typed languages means we dont tell language the type of data of var they automatically decide which type of data is that 
#if not than it is called static typed lang 