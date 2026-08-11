def rightMostNonZero(n):
    pro=1
    for i in n:
        pro*=i
    while pro%10==0:
        pro //=10
    return (pro%10)

res=rightMostNonZero([3,23,30,45])
print(res)