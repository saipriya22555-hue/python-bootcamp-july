
from abc import ABC, abstractmethod


class Employee(ABC):
    def __init__(self, name, salary):
        self.name = name
        self.salary = salary

    @property
    def salary(self):
        return self.__salary

    @salary.setter
    def salary(self, value):
        if value > 0:
            self.__salary = value
        else:
            print("Invalid Salary! Please enter a positive amount.")

    @abstractmethod
    def calculate_salary(self):
        pass


class PermanentEmployee(Employee):
    def __init__(self, name, salary):
        super().__init__(name, salary)

    def calculate_salary(self):
        print(f"Monthly Salary     : ₹{self.salary:,}")


class ContractEmployee(Employee):
    def __init__(self, name, daily_wage, working_days):
        salary = daily_wage * working_days
        super().__init__(name, salary)
        self.daily_wage = daily_wage
        self.working_days = working_days

    def calculate_salary(self):
        print(f"Daily Wage         : ₹{self.daily_wage:,}")
        print(f"Working Days       : {self.working_days}")
        print(f"Total Salary       : ₹{self.salary:,}")


def show_salary(employee):
    employee.calculate_salary()


emp1 = PermanentEmployee("Sai", 25000)

print("\nEmployee Name      :", emp1.name)
print("Employee Type      : Permanent")
emp1.calculate_salary()

print("\nUpdated Salary     :")
emp1.salary = 30000
emp1.calculate_salary()

print("\nSalary Validation  :")
emp1.salary = -5000
emp1.calculate_salary()


emp2 = ContractEmployee("Priya", 1000, 25)

print("\nEmployee Name      :", emp2.name)
print("Employee Type      : Contract")
show_salary(emp2)
