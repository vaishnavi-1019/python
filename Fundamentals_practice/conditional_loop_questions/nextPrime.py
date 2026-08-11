def isPrimeCheck(n):
    if n<=1:
        return False
    for i in range(2,int(n**0.5)+1):
        if n%i==0:
            return False
    return True

def nextPrime(n):
    n+=1
    while not isPrimeCheck(n):
        n+=1
    return n
