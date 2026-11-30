m=int(input())
n=int(input())
alphabet="ABCDEFGHIJKLMNOPQRSTUVWXYZ"
k=0
for i in range(m):
    for j in range(n):
        if i==0 or i==m-1 or j==0 or j==n-1:
            print(alphabet[k],end=" ")
        else:
            print(" ",end=" ")
        k+=1
    print()