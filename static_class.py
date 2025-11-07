class Employee:
    def __init__(self,name,position):
        self.name=name
        self.position=position
    def get_info(self):
        return f"{self.name} is {self.position}"
    @staticmethod
    def is_valid_position(position):
        valid_position=["manager","cook","cashier","consultant"]
        return position in valid_position
employee1=Employee("fenet","manager")
print(employee1.get_info())
print(Employee.is_valid_position("manage"))
