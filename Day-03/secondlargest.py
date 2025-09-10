#Find second largest element in list
def sec(n,a):
    max=a[0]
    for i in range(n):
        if max<a[i]:
            max=a[i]
    a.remove(max)
    max2=a[0]
    for i in range(n-1):
        if max2<a[i]:
            max2=a[i]
    return max2

def addn(n):
    a=[]
    for i in range(n):
        x=int(input(f"Enter val {i+1}: "))
        a=a+[x]
    return a

n=int(input("Enter number of elements: "))
x=addn(n)
k=sec(n,x)
print(k)
    