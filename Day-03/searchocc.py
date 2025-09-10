#All occurences of char in string
def occ(x,k):
    l=[]
    for i in range(len(x)):
        if(k==x[i]):
            l.append(i)
    print(f"Occurence: {l}")

s=input("Enter String: ")
k=input("Enter character: ")
occ(s,k)
