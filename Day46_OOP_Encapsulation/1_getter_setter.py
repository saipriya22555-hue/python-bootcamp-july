class Student:
    def __init__(self, mark):
        self.__mark = mark

    def get_mark(self):       
        return self.__mark

    def set_mark(self, mark):
        if 0 <= mark <= 100:
           
            print("Valid Mark")
            self.__mark = mark
        else:
            print("Invalid Mark")
s = Student(95)

print(s.get_mark())

s.set_mark(98)

print(s.get_mark())
