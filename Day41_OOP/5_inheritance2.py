class Person:
    def show_name(self):
        print("Sai")

class Student(Person):
    def show_course(self):
        print("Computer Science")
class Result(Student):
    def show_mark(self):
        print("85")
r=Result()
r.show_name()
r.show_course()
r.show_mark()
