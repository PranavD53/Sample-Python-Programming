#Find length of string ,compare and conactenate
def length(x):
    c=0
    for _ in x:
        c+=1
    print(f"Length of {x} is {c}")

def comp(a,b):
    if(a==b):
        print(f"{a} and {b} are same")
    else:
        print(f"{a} and {b} are not same")

def conc(a,b):
    print(f"Concatenated string is {a+b}")

a=input("Enter string 1: ")
b=input("Enter string 2: ")
length(a)
length(b)
comp(a,b)
conc(a,b)