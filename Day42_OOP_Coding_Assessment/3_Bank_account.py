class BankAccount:
    def __init__ (self,name,balance):
        self.name=name
        self.balance=balance

    def deposit(self,amount):
        self.balance = self.balance + amount
        print("Deposited")
    def withdraw(self,amount):
        
        if (amount<=self.balance):
            self.balance = self.balance - amount
            print("withdraw successfully")
        else:
            print("Insufficient balance")
        
    def display(self):
        print("Name:",self.name)
        print("Balance:",self.balance)

s1 = BankAccount("sai", 10000)
s1.deposit(11000)
s1.withdraw(6000)
s1.display()
