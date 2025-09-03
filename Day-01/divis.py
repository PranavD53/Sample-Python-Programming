#Check if number is is divisble by 5 or 11 or not
def isDiv5_11(n):
    if(n%5==0 and n%11==0):
        return "Divisible by both 5 and 11"
    elif(n%11==0):
        return "Divisible by 11"
    elif(n%5==0):
        return "Divisible by 5"
    else:
        return "Not divisible by both"
print(isDiv5_11(60))