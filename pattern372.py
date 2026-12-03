a=input()
b=int(input())
count=0
for i in a:
    if i==chr(b):
        count+=1
print(count)