a=input()
starting=0
for i in a:
    if i==" ":
        break
    else:
        starting=starting+1
first_world=a[:starting]
uppercase=first_world.upper()
new_sentens=uppercase+a[starting:]
print(new_sentens)