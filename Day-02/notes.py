#Program to count total number of notes
def ct(c):
    z=0
    notes=[2000,500,200,100,50,20,10,5,2,1]
    x={}
    for i in notes:
        x[i]=c//i
        c=c%i
    for j in x.values():
        z+=j
    return z
n=int(input("Enter Cost: "))
print("Notes are: ",ct(n))
