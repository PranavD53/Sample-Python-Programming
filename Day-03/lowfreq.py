#Find lowest freq char
def lowfreq(s):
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
    min=z[0]
    v=0
    for i in range(len(z)):
        if(min>z[i]):
            max=z[i]
            v=i
    print(f"Min Frequency Character is {y[v]} and frequency is {min}")

s=input("Enter String: ")
lowfreq(s)