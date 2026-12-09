class Father:
    def father_skill(self):
        print("Gardening")

class Mother:
    def mother_skill(self):
        print("Cooking")
class Child(Father,Mother):
    def own_skill(self):
        print("Drawing")
r=Child()
r.father_skill()
r.mother_skill()
r.own_skill()
