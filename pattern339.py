a=int(input())
b=(2*a)-1
for i in range(1,b+1):
    if i==a or i==1 or i==b:
        print("* "*a)
    elif i<a:
        print("* ")
    else:
        space=2*(a-1)*" "
        print(space+"* ")