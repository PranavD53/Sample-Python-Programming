#Write perfect numbers between 1 and n
n=int(input("Enter n: "))
for i in range(1,n+1):
    temp=0
    for j in range(1,(i//2)+1):
        if(i%j==0):
            temp+=j
    if(temp==i):
        print(i,end=" ")
