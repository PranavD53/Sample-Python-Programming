#Calculate Simple Interest and Total amount(principal+SI)
p=int(input("Enter Principal: "))
t=int(input("Enter Time (in years): "))
r=int(input("Enter Rate (%): "))
si=p*t*r/100
print("Simple Interest is ",si)
print("Total Amount is ",(si+p))