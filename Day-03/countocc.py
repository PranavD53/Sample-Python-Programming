#Count occurences of char in string
def occ(x,k):
    c=0
    for i in range(len(x)):
        if(k==x[i]):
            c+=1
    print(f"Count: {c}")

s=input("Enter String: ")
k=input("Enter character: ")
occ(s,k)
