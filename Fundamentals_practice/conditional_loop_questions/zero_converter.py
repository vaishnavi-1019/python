
def pos(n):
    res=[]
    for i in range(n-1,-1,-1):
        res.append(i)
    print(res)
def neg(n):
    res=[]
    for i in range(n,1,1):
        res.append(i)
    print(res)

n=int(input("Enter number:"))
if n>0:
    pos(n)
elif n<0:
    neg(n)
elif n==0:
    print('already zero')
else:
    print("invalid input")