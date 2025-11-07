class Engine:
    def start(self):
        print("engine started")
class Car:
    def __init__(self):
        self.engine=Engine()
    def start(self):
        self.engine.start()
car=Car()
car.start()