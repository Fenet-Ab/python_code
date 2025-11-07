from abc import ABC,abstractmethod
class Vehicle(ABC):
    @abstractmethod
    def go(self):
        pass
    @abstractmethod
    def stop(self):
        pass
class Car(Vehicle):
    def stop(self):
        print("stop the car")
    def go(self):
        print("ride the car")
class Motorcycle(Vehicle):
    def stop(self):
        print("stop the motor")
    def go(self):
        print("ride the motor")
motor=Motorcycle()
motor.go()
car=Car()
car.go()
car.stop()