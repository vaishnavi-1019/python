#create
name='vishu'

word='cat'
#length of string -len()
print(len(word))

#cannot change particular string's character 
# lan='python'
# lan[2]='r'  #not valid 

#index based - start from 0
print(word[0])
print(word[-1]) #last char 

#slicing
print(word[0:4]) #start:end:step end is excluded
print(word[:3]) #default start is 0
print(word[3:]) #default end is the last char of word 
print(word[::2]) #2 steps so 2 char skip by default step is 1
print(word[::-1]) #to reverse the string 


#methods of strings

# 1) upper 
print(word.upper())

# 2) lower
f="KNDKDN"
print(f.lower())

#example
r=input("Enter YES to confirm booking:")
if r.upper()=="YES":
    print("success")
else:
    print("re-try")

# 3) strip - remove empty space from string from start and last 
name=input("Enter your name:")
print(name.strip())

# 4) replace 
sen='i love java'
print(sen.replace('java','python'))

# 5) startswith
url='https:/google.com'
print(url.startswith('https'))

# 6) endswith 
email = 'vishu@gmail.com'
print(email.endswith('.com'))