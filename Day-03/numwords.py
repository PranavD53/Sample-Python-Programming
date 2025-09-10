#Find number of words in a string
def num(x):
    l=x.split()
    print(f"Number of words in string '{x}' are: {len(l)}")

x=input("Enter String: ")
num(x)