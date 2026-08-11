def sumAvg(li):
    sum=0
    for i in li:
        sum+=i
    a=sum/len(li)
    return sum,a
li=[1,2,3,4]
s,a=sumAvg(li)
print('sum:',s,"avg:",a)