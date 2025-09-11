'''You are asked to design a simple Payment System that can handle different payment methods.
Requirements:
Create a base class Payment with a method pay(amount).
Create three child classes that override the pay(amount) method:
CashPayment → print "Paid ₹<amount> in cash"
CardPayment → print "Paid ₹<amount> using credit/debit card"
UPIPayment → print "Paid ₹<amount> using UPI"
Task:
Create a list of payment objects (CashPayment, CardPayment, UPIPayment).
Loop through them and call pay(1000).
Each object should print a different message.'''

class Payment:
    def __init__(self):
        pass
    def pay(a):
        print(f"Paid ₹{a}")

class CashPayment(Payment):
    def pay(self,a):
        print(f"Paid ₹{a} in cash")

class CardPayment(Payment):
    def pay(self,a):
        print(f"Paid ₹{a} using credit/debit card")

class UPIPayment(Payment):
    def pay(self,a):
        print(f"Paid ₹{a} using UPI")

o1=[CashPayment(),CardPayment(),UPIPayment()]
for x in o1:
    x.pay(1000)