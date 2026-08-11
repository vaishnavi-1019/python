import sys
def secondlarge(li):
    first=max(li)
    second=-sys.maxsize - 1
    for i in li:
        if i!=first and i>second:
            second=i
    print(second)
secondlarge([1,2,3,4])
    