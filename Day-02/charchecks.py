#Check if input character is alphabet, digit or special charS

def check(c):
    if(c.isalpha()):
        return "Is Alphabet"
    elif(c.isdigit()):
        return "Is Digit"
    else:
        return "Is Special Character"
    
x=input("Enter character: ")
print(check(x))