#print unique elements in list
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
def uniq(a):
    y=freq(a)
    n=len(a)
    for i in range(n):
        if(y[i]>1):
            a.remove(a[i])
    return a
n=int(input("Enter number of elements: "))
x=addn(n)
print(uniq(x))