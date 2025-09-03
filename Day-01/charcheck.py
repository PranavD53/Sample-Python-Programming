#Check char is alphabet or not
def isChar(x):
    if(x in range(0,10)):
        return "Is Digit"
    else:
        return "Is character"
print(isChar(8))