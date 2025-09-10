#Create empty list,add elements in runtime and display them
def addn(n):
    a=[]
    for i in range(n):
        x=int(input(f"Enter val {i+1}: "))
        a=a+[x]
    return a
n=int(input("Enter number of elements: "))
x=addn(n)
print(x)