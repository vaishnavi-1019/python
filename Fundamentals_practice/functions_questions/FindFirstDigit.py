def findFirstDigit(n):
    while n>=10:
        n //= 10
    return n
print(findFirstDigit(93948))