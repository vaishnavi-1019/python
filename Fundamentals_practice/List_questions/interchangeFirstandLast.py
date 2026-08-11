def change(li):
    n=len(li)
    li[0],li[n-1]=li[n-1],li[0]
    print(li)
change([1,2,3,4])