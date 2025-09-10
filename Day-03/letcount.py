'''
input=aaabca
output=a4b1c1'''

def letcount(s):
    str=""
    x=set(s)
    y=list(x)
    y.sort()
    for i in range(len(y)):
        c=0
        for j in range(len(s)):
            if(y[i]==s[j]):
                c+=1
        str+=y[i]+f"{c}"
    print(str)

s=input("Enter String: ")
letcount(s)