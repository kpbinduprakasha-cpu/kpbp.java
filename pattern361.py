a=input()
count=0
count_r=0
count_q=0
for i in a:
    if i=="A" or i=="E" or i=="I" or i=="O" or i=="U" or i=="a" or i=="e" or i=="i" or i=="o" or i=="u":
        count+=1
    elif i==" ":
        count_q+=1
    else:
        count_r+=1
print(count)
print(count_r)