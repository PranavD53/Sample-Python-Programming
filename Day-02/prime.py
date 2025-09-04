#Checking if number is prime
def prime(n):
    c=0
    i=1
    while i<=n/2:
        if(n%i==0):
            c+=1
        i+=1
    if(c==1):
        return "Is Prime"
    else:
        return "Not Prime"
    
n =int(input("Enter n: "))
print(prime(n))