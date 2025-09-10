#Display Negative numbers
def addn(n):
    a=[]
    for i in range(n):
        x=int(input(f"Enter val {i+1}: "))
        a=a+[x]
    return a
n=int(input("Enter number of elements: "))
x=addn(n)
res=[x[j]for j in range(n) if x[j]<0]
print(res)