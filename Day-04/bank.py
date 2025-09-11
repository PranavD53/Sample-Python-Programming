#Create Bank Account class and do the following
class BankAccount:
    def __init__(self):
        pass
    __balance=0
    def deposit(self,a):
        self.__balance+=a
        print(f"{a} deposited succesfully")
    def withdraw(self,a):
        if((self.__balance-a)>0):
            self.__balance=self.__balance-a
            print(f"{a} withdrawn succesfully")
        else:
            print("Insufficient funds")
    def get_balance(self):
        print(f"Balance is {self.__balance}")


o= BankAccount()
o.deposit(5000)
o.withdraw(2000)
o.get_balance()