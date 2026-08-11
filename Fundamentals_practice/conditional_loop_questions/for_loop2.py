#only print character of odd index 
s=input("Enter string:")
sli=[s[i] for i in range(0,len(s)) if i%2==0]
print(str(sli))