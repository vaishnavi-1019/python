n=int(input('Enter number:'))
res=[]
for i in range(1,n+1):
    if n%i==0:
        res.append(i)
res.sort()
print(res)