'''Enter Consumer Number, name and present and last month readings, calculate total units and current bill
cost 1-50->3.80,51-100->4.20,100-200->5.10,200-300->6.30,above 300->7.50 and print all details with current bill'''

def calc1(u):
    return u*3.80
def calc2(u):
    return u*4.20
def calc3(u):
    return u*5.10
def calc4(u):
    return u*6.30
def calc5(u):
    return u*7.50
def calcCost(u):
    if(u>=1 and u<=50):
        return calc1(u)
    elif(u>50 and u<=100):
        return calc1(50)+calc2(u-50)
    elif(u>100 and u<=200):
        return calc1(50)+calc2(50)+calc3(u-100)
    elif(u>200 and u<=300):
        return calc1(50)+calc2(50)+calc3(100)+calc4(u-200)
    else:
        return calc1(50)+calc2(50)+calc3(100)+calc4(100)+calc5(u-300)
c_num=input("Enter Number: ")
c_name=input("Enter Name: ")
pmr,lmr=map(int,input("Enter present and last month readings: ").split())
print("Customer Number: ",c_num)
print("Customer Name: ",c_name)
print("Present Month Reading: ",pmr)
print("Last Month Reading: ",lmr)
units=pmr-lmr
cost=calcCost(units)
print("Total Units: ",units)
print("Final Cost: ",round(cost,3))