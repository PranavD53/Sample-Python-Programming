'''Enter Consumer Number, name and present and last month readings, calculate total units and current bill
cost per unit=3.80 and print all details with current bill'''

c_num=input("Enter Number: ")
c_name=input("Enter Name: ")
pmr,lmr=map(int,input("Enter present and last month readings: ").split())
print("Customer Number: ",c_num)
print("Customer Name: ",c_name)
print("Present Month Reading: ",pmr)
print("Last Month Reading: ",lmr)
units=pmr-lmr
cost=units*3.80
print("Total Units: ",units)
print("Final Cost: ",round(cost,3))