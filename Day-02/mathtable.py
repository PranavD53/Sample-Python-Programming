#Display mathematical table
def show(n):
    for i in range(1,11):
        print(f"{n}x{i}={n*i}",end="\n")
n=int(input("Enter n: "))
show(n)