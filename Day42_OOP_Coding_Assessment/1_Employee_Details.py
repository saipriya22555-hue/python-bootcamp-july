class Employee:
    def __init__ (self,name,age,salary):
        self.name=name
        self.age=age
        self.salary=salary
        
    def display(self):
        print("Employee Name:",self.name)
        print("Employee Age:",self.age)
        print("Employee Salary:",self.salary)
e1=Employee("sai",20,5000000)
e2=Employee("monisha",19,5500000)
e1.display()
e2.display()
