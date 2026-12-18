class Student:
    def __init__(self,name,mark):
        self.__mark = mark
        self.__name=name
       

    @property
    def mark(self):
        return self.__mark

    @mark.setter
    def mark(self, value):
        if 0 <= value <= 100:
            self.__mark = value
        else:
            print("Invalid Mark")
    def display(self):

        print("Name:", self.__name)
        print("Mark:",self.__mark)

s = Student("sai",95)

print(s.mark)  

s.mark = 98

print(s.mark)
s.display()
s.mark = 150
s.display()
