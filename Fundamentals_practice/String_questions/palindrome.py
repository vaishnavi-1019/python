def palindrome(s):
    rev=s[::-1]
    print(rev)
    if s==rev:
        return True
    else:
        return False
print(palindrome('naman'))