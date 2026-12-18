class BankAccount:
    def __init__(self,name,balance):
        
        self.__balance=balance
        self.__name=name
    @property
    def balance(self):
        return self.__balance

    def deposit(self, amount):
       if amount > 0:
           self.__balance += amount
       else:
           print("Invalid deposit amount")
    def withdraw(self, amount):
        if amount > 0 and amount <= self.__balance:
            self.__balance -= amount
        else:
            print("Invalid withdraw amount")

    def display(self):
        print("Account holder name:",self.__name)
        print("Current balance:",self.__balance)

        
account = BankAccount("Sai", 5000)

account.display()
account.deposit(1000)
account.withdraw(2000)
account.display()           
account.deposit(-500)
account.withdraw(10000)
account.display()           
