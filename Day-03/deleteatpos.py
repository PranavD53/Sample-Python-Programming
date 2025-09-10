#Delete element at specific position of list
def addn(n):
    a=[]
    for i in range(n):
        x=int(input(f"Enter val {i+1}: "))
        a=a+[x]
    return a

def tesey(a,k):
    return a[:k]+a[k+1:]


n=int(input("Enter number of elements: "))
x=addn(n)
k=int(input("Enter position: "))
y=tesey(x,k)
print(y)