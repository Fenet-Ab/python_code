#class methods -allow operations related to the class itself
#take(cls) as the first parameter,which represent the class itself
#Instance methods = best for operations on instances of the class(object)
#class methods = best for class-level data or require access to the class itself
class Student:
    count=0
    def __init__(self,name,gpa):
        self.name=name
        self.gpa=gpa
        Student.count+=1
    #instance method
    def get_info(self):
        return f"{self.name} has {self.gpa} gpa"
    @classmethod
    def get_count(cls):
        return f"total number of students:{cls.count}"
student1=Student("fenet","3.6")
student2=Student("fen","3.5")
student3=Student("fenu","3.9")
print(Student.get_count())