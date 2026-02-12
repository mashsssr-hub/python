#Functions/methods - A block of code used to perform a task
#Standard-library functions

y = max(45, 78, 89, 43, 2, 456, 7895, 56)
print("The maximum value is", y)

x = min(45, 78, 89, 43, 2, 456, 7895, 56)
print("The minimum value is", x)
print()

#User-defined functions
def name():
    print("Jean")

name() #Callin a function

def add():
    x = int(input("Enter a x "))
    y = int(input("Enter a y"))
    print(x+y)



add()

def dog(name,breed,age):
    print(name,breed,age)

dog("Bob","German Shepherd",18)

#A program to display details of 5 employees at eMobilis

#Use a user-defined function with the help of parameters and arguments

#Details - Fullname, position, gender, age
def employee(fullname, position, gender, age):
    print(fullname,position,gender,age)
employee("Don Toliver","Chairman","Male","24")
employee("21 Savage","Vice-chairman","Male","21")
employee("Travis Scott","Secretary","Male","25")
employee("Lil Tecca","Treasurer","Male","20")