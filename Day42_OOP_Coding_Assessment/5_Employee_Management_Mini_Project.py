class Employee:
    def __init__ (self,name,ID,salary):
        self.name=name
        self.ID=ID
        self.salary=salary

    def display(self):
        print("\n""Name:", self.name)
        print("ID:", self.ID)
        print("Salary:", self.salary)
    def increase_salary(self,amount):
        self.salary=self.salary+amount
    def update_salary(self):
        print("Updated Salary:", self.salary)
    def check_salary(self):
        if self.salary>=50000:
            print("Good Salary")
        else:
            print("Needs Improvement")
e1=Employee("Sai",444,6000000)

e2=Employee("priya",555,5000000)

e1.display()
e1.increase_salary(60000)
e1.update_salary()
e1.check_salary()

e2.display()
e2.increase_salary(50000)
e2.update_salary()
e2.check_salary()
