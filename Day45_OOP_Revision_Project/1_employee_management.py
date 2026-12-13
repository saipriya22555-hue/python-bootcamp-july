from abc import ABC, abstractmethod

class Employee(ABC):
    @abstractmethod
    def calculate_salary(self):
        pass
    
    def __init__ (self,name,emp_id):
        self.name=name
        self.emp_id=emp_id

    def display_details(self):
        print("\nEmployee name:",self.name)
        print("Employee ID:",self.emp_id)

    
class PermanentEmployee(Employee):
    def __init__ (self,name,emp_id,basic_salary):
        super().__init__(name,emp_id)
        self.basic_salary=basic_salary
    def calculate_salary(self):
        print("salary:",self.basic_salary)
class ContractEmployee(Employee):
    def __init__ (self,name,emp_id,basic_salary,working_days):
        super().__init__(name,emp_id)
        self.working_days=working_days
        self.basic_salary = basic_salary
    def calculate_salary(self):
        print("salary:",self.basic_salary)
    def display_details(self):
        print("\nEmployee name:",self.name)
        print("Employee ID:",self.emp_id)
        print("working days",self.working_days)
def show_salary(employee):
    employee.calculate_salary()


emp1 = PermanentEmployee("Sai", 444, 1500000)
emp2 = PermanentEmployee("Priya", 111, 2000000)
emp1.display_details()
show_salary(emp1)
emp2.display_details()
show_salary(emp2)

ce=ContractEmployee("monisha",123,25000,25)
ce.display_details()

show_salary(ce)

