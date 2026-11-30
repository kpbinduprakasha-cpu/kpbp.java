n=int(input())
for i in range(1,n*2):
    if i<=n:
        left=n-i
        right=i-1
        num=i
    else:
        left=i-n
        right=2*n-i-1
        num=2*n-i
        
    if  i==1 or i==2*n-1:
        print(" "*(n-1)+"1")
    else:
        print(" "*left+"1"+" "*(2*right-1)+str(num))
        