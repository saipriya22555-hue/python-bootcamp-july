class Person:
    def __init__ (self,name,age):
        self.name=name
        self.age=age

    def display_person(self):
        
        print("Name:",self.name)
        print("Age:",self.age)
class Employee(Person):
    def __init__(self, name, age, salary):
        super().__init__(name, age)
        self.salary=salary
        
    def display_employee(self):
        
        print("Salary:",self.salary)
class Manager(Employee):
    def __init__(self, name, age, salary,department):
        super().__init__(name, age,salary)
        self.department=department
        
           
    def display_manager(self):
        
        print("Department:",self.department)

s1 =Manager("sai",20,600000,"AI&ML")
s1.display_person()
s1.display_employee()
s1.display_manager()
