s=input()
first_world="z"
last_world="a"
word=""
for i in range(len(s)):
    char=s[i]
    if char !=" ":
        word+=char
        
    if char==" " or i==len(s)-1:
        if word.lower()<first_world.lower():
            first_world=word
        if word.lower()>last_world.lower():
            last_world=word
        word=""
        
first_and_last_word=first_world+" "+last_world
print(first_and_last_word)