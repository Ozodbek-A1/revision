class Person:
    def __init__(self,name,age):
        self.name=name
        self.age=age

    def show_info(self):
        print("Name:",self.name)
        print("Age:",self.age)

class Student(Person):
    def __init__(self,name,age,grade):
        Person.__init__(self,name,age)
        self.grade=grade

    def show_info(self):
        print("Name:",self.name)
        print("Age:",self.age)
        print("Grade:",self.grade)

studen1=Student("Shuang","18",100)
studen1.show_info()