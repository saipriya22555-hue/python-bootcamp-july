from abc import ABC,abstractmethod
class Bank(ABC):
    def bank_name(self):
      print("\nWelcome to Bank")
    @abstractmethod
    def interest_rate(self,interest):
        pass
    
class SBI(Bank):
     
     def interest_rate(self,interest):
         self.interest=interest
         print("SBI Interest Rate:",self.interest,"%")
class HDFC(Bank):
     
     def interest_rate(self,interest):
         self.interest=interest
         print("HDFC Interest Rate:",self.interest,"%")
sbi=SBI()
hdfc=HDFC()
sbi.bank_name()
sbi.interest_rate(7)
hdfc.bank_name()
hdfc.interest_rate(8)



         
        
