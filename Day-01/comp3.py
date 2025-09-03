#Comparing value of 3 numbers
def comp_3(a,b,c):
    if(a>b):
        if(a>c):
            return "a is greatest"
        else:
            return "c is greatest"
    else:
        if(b>c):
            return "b is greatest"
        else:
            return "c is greatest"
print(comp_3(10,5,11))