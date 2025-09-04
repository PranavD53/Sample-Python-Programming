#Write armstrong numbers between 1 and n
n=int(input("Enter n: "))
for i in range(1,n+1):
    temp=0
    x=i
    while x>0:
        temp=temp+(x%10)**3
        x=x//10
    if(temp==i):
        print(i,end=" ")
