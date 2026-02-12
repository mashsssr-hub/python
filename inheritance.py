#Parent class/Super class/Base class
class Animal:
    isMammal = True
    def speak(self):
        print("Animal is speaking")

    def move(self):
        print("Animal is moving")

#Child class/Sub class/Derived class
class cat(Animal):
    def sound(self):
        print("cat is meowing")

    def climb(self):
        print("cat is climbing a tree")

class horse(Animal):
    hasTail = True
    def speak(self):
        print("Horse is speaking")
    def neigh(self):
        print("horse is neighing")

a = Animal()
c = cat()
h = horse()