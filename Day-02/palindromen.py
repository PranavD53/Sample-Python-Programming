#Write palindrome numbers between 1 and n
n=int(input("Enter n: "))
for i in range(1,n+1):
    temp=0
    x=i
    while x>0:
        temp=temp*10+(x%10)*10
        x=x//10
    if(temp==i):
        print(i,end=" ")
