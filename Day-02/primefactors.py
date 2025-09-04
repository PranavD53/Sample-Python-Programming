#Find prime factors of a number
def prime(n):
    c=0
    i=1
    while i<=n/2:
        if(n%i==0):
            c+=1
        i+=1
    if(c==1):
        return True
    else:
        return False
    
n=int(input("Enter n: "))
for i in range(1,n+1):
    if(n%i==0):
        if(prime(i)):
            print(i,end=" ")
