#Remove duplicate value in list
def addn(n):
    a=[]
    for i in range(n):
        x=int(input(f"Enter val {i+1}: "))
        a=a+[x]
    return a

def remdup(a):
    z=set(a)
    return list(z)

n=int(input("Enter number of elements: "))
x=addn(n)
print(remdup(x))