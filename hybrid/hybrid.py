class Bankaccount:
    def __init__(self, name, balance):
        self.name = name 
        self.__balance = balance 

    def get_balance(self):
        return self.__balance

    def deposited(self, amount):
        if amount > 0:
            self.__balance += amount
            print("Amount Deposited:", amount)
        else:
            print("Invalid Amount")

    def withdraw(self, amount):
        if amount <= self.__balance:
            self.__balance -= amount  
            print("Amount withdraw:", amount)
        else:
            print("Insufficient Balance")


class ATM(Bankaccount):
    def show_details(self):
        print("\n-- Account Details ---")
        print("Name:", self.name)
        print("Balance:", self.get_balance())


a = ATM("Mysterious Black", 1000)

a.show_details()
a.deposited(500)
a.withdraw(200)
a.show_details()