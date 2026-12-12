from abc import ABC,abstractmethod
class Animal(ABC):
    @abstractmethod
    def sound(self):
        pass
class Dog(Animal):
    def sound(self):
        print("Dog barks")
class Cat(Animal):
    def sound(self):
        print("Cat meows")
d1=Dog()
c1=Cat()
d1.sound()
c1.sound()

from abc import ABC,abstractmethod
class Shape(ABC):
    @abstractmethod
    def area(self, l, b):
        pass

    @abstractmethod
    def perimeter(self, l, b):
        pass
class Rectangle(Shape):
    def area(self,l,b):
        self.l=l
        self.b=b
        area_value = l * b
        print("\nArea:", area_value)
        
    def perimeter(self,l,b):
        self.l=l
        self.b=b
        perimeter_value = 2*(l + b)
        print("Perimeter:", perimeter_value)
r=Rectangle()
r.area(10,5)
r.perimeter(10,5)

from abc import ABC,abstractmethod
class Payment(ABC):
     @abstractmethod
     
     def pay(self,amount):
         pass
     def payment_status(self):
         print("Payment processing completed")
    
class UPI(Payment):
    def pay(self,amount):
        self.amount=amount
        print("\nPaid using UPI:",self.amount)
   
class Card(Payment):
    def pay(self,amount):
        self.amount=amount
        print("\nPaid using Card:",self.amount)
    
    
u=UPI()
c=Card()
u.pay(500)
u.payment_status()

c.pay(600)
c.payment_status()

































