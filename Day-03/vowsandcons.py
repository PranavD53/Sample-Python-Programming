#Find number of vowels and consonants

def vandc(s):
    x=s.lower()
    v=0
    c=0
    for i in range(len(x)):
        if(x[i]=='a'or x[i]=='e' or x[i]=='i'or x[i]=='o'or x[i]=='u'):
            v+=1
        else:
            c+=1
    return v,c
s=input("Enter String: ")
print(f"Count of vowels and consonants are {vandc(s)}")