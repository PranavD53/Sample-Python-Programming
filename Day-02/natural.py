#Display n natural numbers
def displayn(x):
    i=1
    while i<=x:
        print(i,end=" ")
        i+=1

x=int(input("Enter n: "))
displayn(x)