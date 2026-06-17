class Person:
    def __init__(self,name,age):
        self.name=name
        self.age=age

    def show_info(self):
        print("name:",self.name)
        print("age:",self.age)

class Teacher(Person):
    def __init__(self,name,age,subject):
        super().__init__(name,age)
        self.subject=subject

    def show_info(self):
        super().show_info()
        print("subject:",self.subject)

teacher1=Teacher("Shuang","18",100)
teacher1.show_info()
