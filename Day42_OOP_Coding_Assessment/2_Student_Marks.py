class Student:
    def __init__ (self,name,maths,physics,chemistry):
        self.name=name
        self.maths=maths
        self.physics=physics
        self.chemistry=chemistry
    def calculate_total(self):
        self.total=self.maths+self.physics+self.chemistry
    def calculate_average(self):
        self.average=self.total/3
        
    def display(self):
        print("Name:",self.name)
        print("Total Mark:",self.total)
        print("Average Mark:",self.average)
m1=Student("sai",90,85,85)
m2=Student("priya",90,94,89)
m1.calculate_total()
m1.calculate_average()
m1.display()
m2.calculate_total()
m2.calculate_average()
m2.display()
