def isAnagram(a,b):
    return sorted(a)==sorted(b)
a=input("enter the string")
b=input("enter the  2nd string")
print(isAnagram(a,b))
