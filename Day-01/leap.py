#Checking leap year
def isLeap(n):
    if((n%4==0 and n%100!=0) or (n%400==0)):
        return "Is Leap"
    else:
        return "Not Leap"
print(isLeap(2000))