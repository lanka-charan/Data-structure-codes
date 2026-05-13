def addsum(l,t):
    for i in range (len(l)):
        for j in range (i,len(l)):
            if(l[i]+l[j]==t):
                return i,j
l=list(map(int,input("Enter elements with spaces").split()))
t=int(input("Enter large value"))            
print(addsum(l,t))            