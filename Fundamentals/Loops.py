#loops - for repetative work 
for  i in range(1,6):
    print(i)

for j in range(10,0,-1):
    print(j)

# 1 to 100 even numbers print 
for k in range(1,101):
    if k % 2 == 0:
        print(k)

# step1 
# step2
# step3
# step4
# step5
for i in range(1,6):
    print('step',i)

for i in range(6,0,-1):
    print(i)

for i in range(6):
    print('python')

#while

#1 to 10
i=1
while i<=10:
    print(i)
    i+=1

#1 to 20 even 
j=1
while j<=20:
    if j%2==0:
        print(j)
    j+=1


#10 to 1 reverse 
k=10
while k>=1:
    print(k)
    k-=1


#break 
i=1
while i<=10:
    if i==6:
        break
    print(i)
    i+=1


#break 
li=[1,2,3,4,5]
for n in li:
    print(n)
    if n==3:
        print("found 3 now breaking...")
        break


#continue -skip and continue 
li=[1,3,-4,23,-2]
for i in li:
    if i<0:
        continue
    print(i)

#pass -nothing for now value add later
n=4
if n==4:
    pass

