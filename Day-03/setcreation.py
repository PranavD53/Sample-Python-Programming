#Add elements and display set
def adds(n):
    a=set()
    for i in range(n):
        x=int(input(f"Enter val {i+1}: "))
        a=a|{x}
    return a
n=int(input("Enter number of elements: "))
x=adds(n)
print(x)