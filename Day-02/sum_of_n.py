#Sum of n natural numbers
def sumn(n):
    sum=0
    i=0
    while(i<=n):
        sum+=i
        i+=1
    return sum

n= int(input("Enter n: "))
print(sumn(n))