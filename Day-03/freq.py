#Find frequency of each element
def addn(n):
    a=[]
    for i in range(n):
        x=int(input(f"Enter val {i+1}: "))
        a=a+[x]
    return a

def freq(a):
    l=[]
    for i in range(len(a)):
        c=0
        for j in range(len(a)):
            if a[i]==a[j]:
                c+=1
        l.append(c)
    return l

n=int(input("Enter number of elements: "))
x=addn(n)
y=freq(x)
for i in range(n):
    print(f"{x[i]}->{y[i]}")