#control statement - for control flow 

#conditional statement - path change by true false 
#if elif else

#if
n=5
if n>4:
    print("n is greater than 4")

#else
#vote eligible
age=40
if age>18:
    print("vote")
else:
    print("no vote")

#even odd
num=34
if n%2==0:
    print("even")
else:
    print("odd")

#elif
#posiitve negative zero
d=45
if d>0:
    print("positive")
elif d==0:
    print("zero")
else:
    print("negative")

#amount code
amount=int(input("Enter total amount:"))
if amount>=5000:
    print("10 percent discount")

    print("Enter mode of payment:")
    mode=input("A-cash B-card C-UPI")
    if mode=='B':
        print("discount applied")
    elif mode=='A' or mode=='B':
        print("discount not applied")
    else:
        print("in valid mode !!")

elif amount>0 and amount<5000:
    print("not eligible ")
else:
    print("please do shopping")

