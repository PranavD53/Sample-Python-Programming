#Sum of First and Last digit
import math
def sumn(n):
    temp=n
    sum=0
    while n!=0:
        sum+=1
        n=n//10
    return (int(temp//math.pow(10,sum-1)))+temp%10
n=int(input("Enter n: "))
print(sumn(n))