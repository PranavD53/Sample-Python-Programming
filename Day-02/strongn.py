#Write strong numbers between 1 and n
def facn(n):
    sum=1
    i=1
    while(i<=n):
        sum*=i
        i+=1
    return sum
n=int(input("Enter n: "))
for i in range(1,n+1):
    temp=0
    x=i
    while x>0:
        temp=temp+facn(x%10)
        x=x//10
    if(temp==i):
        print(i,end=" ")
