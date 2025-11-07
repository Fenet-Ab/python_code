# inheritance = allows class to inherit attribute and methods from another class helps for code reuseblity and extensablity
class Animal:
    def __init__(self,name,sound):
        self.name=name
        self.sound=sound
    def speak(self):
        print(f"{self.name} can {self.sound}")
    def eat(self):
        print(f"yes {self.name} can eat")
    def sleep(self):
        print(f"{self.name} can sleep")
class Dog(Animal):

    pass
class Cat(Dog):
    pass
cat=Cat("pouse","meaw")
dog=Dog("Bob","bark")
cat.speak()
cat.eat()
