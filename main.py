class Vehicle:
    def __init__(self,make,model,year):
        self.make=make
        self.model=model
        self.year=year
class Car(Vehicle):
    def __init__(self,make,model,year,num_door):
        self.num_door=num_door
        super().__init__(make,model,year)
car=Car("ford","mustang",2025,2)
print(car.num_door)