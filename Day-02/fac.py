#Factorial n natural numbers
def facn(n):
    sum=1
    i=1
    while(i<=n):
        sum*=i
        i+=1
    return sum

n= int(input("Enter n: "))
print(facn(n))