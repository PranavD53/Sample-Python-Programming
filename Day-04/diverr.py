#Division error try else
n= int(input("Enter numerator: "))
d= int(input("Enter denominator: "))
try:
    print("Division is ",n/d)
except:
    print("Error: Division by Zero is not allowed")