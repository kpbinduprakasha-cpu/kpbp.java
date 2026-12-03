n=int(input())
total=0
for i in range(1,n+1):
    m=int(input())
    count=0
    for j in range(1,m+1):
        if m%j==0:
            count+=1
    if count!=2:
        total+=1
print(total)