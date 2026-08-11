a=int(input("Enter first number:"))
b=int(input("Enter second number:"))
while(True):
    print('-----menu-------')
    print('1.addition\n2.substrction\n3.multiplication\n4.division\n5.exit')
    op=int(input("Enter operater(1,2,3,4,5):"))
    if op==1:   
        print(a+b)
    if op==2:
        print(a-b)
    if op==3:
        print(a*b)
    if op==4:
        print(a/b)
    if op==5:
        print('exiting...')
        break
