class Students:
    def __init__(self,name,age,grade):
        self.name = name
        self.age = age
        self.grade = grade

    def show_info(self):
        print(self.name,self.age,self.grade)

student1=Students(name='Aziz',age=22,grade='A')
student2=Students(name='Jalil',age=21,grade='A++')
student1.show_info()
student2.show_info()