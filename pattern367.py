a=input()
count=0
value=""
for i in a:
    if i=="R" and value!="R":
        count+=1
    value+=i
print(count)