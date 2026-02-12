class Student:
    #Attributes
    name="Joy"
    age=10
    gender="Female"
    course="Python"
    #Behaviour/Functions
    def study(self):
        print(self.name,"is awesome")

student1 = Student() #Creating an object
student1.study()
print(student1.name)

student2 = Student()
student2.study()

student3 = Student()
print(student3.name)