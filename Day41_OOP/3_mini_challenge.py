class BankAccount:
    def __init__ (self,name,balance):
        self.name=name
        self.balance=balance

    def deposit(self, amount):
        self.balance = self.balance + amount
    def withdraw(self, amount):
        
        if (amount<=self.balance):
            self.balance = self.balance - amount
            print("withdraw successfully")
        else:
            print("Insufficient balance")
        
    def display(self):
        print("Name:",self.name)
        print("Balance:",self.balance)

s1 = BankAccount("sai", 5000)
s1.deposit(1000)
s1.withdraw(7000)
s1.display()
