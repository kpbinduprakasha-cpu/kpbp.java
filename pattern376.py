a=input()+" "
b=""
small=""
for i in a:
    if i!=" ":
        b+=i
    else:
        if b!="":
            if small =="" or b.lower()<small.lower():
                small=b
            b=""
print(small)