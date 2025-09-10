#Find count of duplicate values in list
def addn(n):
    a=[]
    for i in range(n):
        x=int(input(f"Enter val {i+1}: "))
        a=a+[x]
    return a

def dup(a):
    z=set(a)
    return len(a)-len(list(z))

n=int(input("Enter number of elements: "))
x=addn(n)
print(dup(x))