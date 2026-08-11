def check(li,ele):
    present=False
    for i in li:
        if i==ele:
            present=True
            break
    print(present)
li=[1,2,3,4]
check(li,5)