a=input()
result=""
for i in a:
    if i.isupper():
        result+="_"+i.lower()
    else:
        result+=i
print(result.lstrip("_"))