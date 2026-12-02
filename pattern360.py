m=int(input())
n=int(input())
count_m=0
count_n=0
for i in range(m,n+1):
    if i%2==0:
        count_m+=1
    else:
        count_n+=1
print(count_n)
print(count_m)