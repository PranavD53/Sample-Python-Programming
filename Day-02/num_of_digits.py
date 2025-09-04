#Number of Digits
def sumn(n):
    sum=0
    while n!=0:
        sum+=1
        n=n//10
    return sum
n=int(input("Enter n: "))
print(sumn(n))