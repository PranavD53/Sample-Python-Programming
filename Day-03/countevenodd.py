#Count of total even and odd in a list
def even(a):
    return len([a[i] for i in range(len(a)) if a[i]%2==0 ])
def odd(a):
    return len([a[i] for i in range(len(a)) if a[i]%2!=0 ])

def addn(n):
    a=[]
    for i in range(n):
        x=int(input(f"Enter val {i+1}: "))
        a=a+[x]
    return a

n=int(input("Enter number of elements: "))
x=addn(n)
print(f"Odd count: {odd(x)} and Even count:{even(x)}")