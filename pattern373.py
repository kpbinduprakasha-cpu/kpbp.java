a=input()
for i in a:
    if not (i.isupper() or i.islower() or i.isdigit()):
        print("False")
        break
else:
    print("True")