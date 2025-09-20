n=int(input())
b=1
c=2
for i in range(1,n+1):
    if(i==1 or i==n):
        for j in range(n):
            print(b,end=" ")
            b+=1
        print()
    else:
        for j in range(1,n-1):
            print(" "*(n-c),end=" ")
            c+=1
        for m in range(1):
            print(b)
            b+=1
        
            