#Find number of alphabets,digits and special characters in string
def adscount(x):
    c=0
    d=0
    e=0
    for i in range(len(x)):
        if(x[i].isalpha()):
            c+=1
        elif(x[i].isdigit()):
            d+=1
        else:
            e+=1
    return c,d,e

x=input("Enter String: ")
print(f"Count of alphabets,numbers and special characters are {adscount(x)}")

