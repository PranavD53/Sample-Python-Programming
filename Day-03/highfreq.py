#Find highest freq char
def highfreq(s):
    z=[]
    x=set(s)
    y=list(x)
    y.sort()
    for i in range(len(y)):
        c=0
        for j in range(len(s)):
            if(y[i]==s[j]):
                c+=1
        z.append(c)
    max=z[0]
    v=0
    for i in range(len(z)):
        if(max<z[i]):
            max=z[i]
            v=i
    print(f"Max Frequency Character is {y[v]} and frequency is {max}")

s=input("Enter String: ")
highfreq(s)