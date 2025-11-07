class Prey:
    def __init__(self,name):
        self.name=name

    def flee(self):
        print('the prey is flee')
    def eat(self):
        print("prey is eating")
class Predator(Prey):
    def hunt(self):
        print(f"{self.name} is hunting")
class Dog(Predator):

    pass
class Cat(Dog):
    pass
cat=Cat("meow")
cat.hunt()

