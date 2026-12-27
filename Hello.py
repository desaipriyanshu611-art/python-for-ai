class Teacher:
    def __init__(self,name,salary,exp):
        self.name=name
        self.salary=salary
        self.exp=exp
    def bonus(self,bonus):
    
        return self.salary*bonus
class Faculty(Teacher):
    def faculty(self):
        print("this collage only has Sciece faculty")


teacher1=Teacher("Himanashu",1000,5)
teacher1.bonus(0.5) 
teacher2=Teacher("Rahul",12222,6)
if teacher1.exp>teacher2.exp:
    print("here teacher 1 has more experience!")
else:
    print("Here teacher 2 has more experience")
Teacher3=Faculty("ayush",1000,6)
print(Teacher3.bonus(0.6))

