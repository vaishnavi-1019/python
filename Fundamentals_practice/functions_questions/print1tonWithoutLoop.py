def withoutLoop(i,n):
    if i>n:
        return
    print(i)
    withoutLoop(i+1,n)
withoutLoop(1,5)