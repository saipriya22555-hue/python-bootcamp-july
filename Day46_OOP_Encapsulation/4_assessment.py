class Employee:
    def __init__(self,name,salary):
        self.name=name
        self.__salary=salary
    @property
    def salary(self):
        return self.__salary
    @salary.setter
    def salary(self,value):
        if value > 0:
            self.__salary=value
        else:
            print("Invalid Salary")

    def display(self):
        print("Employee Name:",self.name)
        print("Employee Salary:",self.__salary)
e1=Employee("sai",25000)
print(e1.salary)
e1.salary=30000
e1.display()
e1.salary=-5000
e1.display()
            
