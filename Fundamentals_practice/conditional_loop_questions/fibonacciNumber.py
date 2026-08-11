n=int(input("Enter number:"))
a=0
b=1
for i in range(1,n+1):
    temp,a=a,a+b
    b=temp
print(a)