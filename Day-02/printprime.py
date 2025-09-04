#Check prime numbers from 1 to n
def prime(n):
    c=0
    i=1
    while i<=n/2:
        if(n%i==0):
            c+=1
        i+=1
    if(c==1):
        print(n,end=" ")
    
n =int(input("Enter n: "))
for j in range(2,n):
    prime(j)
    d+=1