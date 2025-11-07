
#object must have minimum necessary attributes/methods
class Animal:
    alive=True
class Dog(Animal):
    def Speak(self):
        print("woof")
class Cat(Animal):
    def Speak(self):
        print("meow")
class Car(Animal):
    def Speak(self):
        print("honk")
animals=[Dog(),Cat(),Car()]
for animal in animals:
    animal.Speak()

