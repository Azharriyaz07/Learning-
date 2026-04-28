class Car:
    def __init__(self, type):
        self.type = type


    @staticmethod
    def start():
        print("car started..")

    @staticmethod
    def stop():
        print("car stopped.")


class ToyotaCar(Car):
    def __init__(self, name, type):
        super().__init__(type) # (super method)
        self.name = name
        super().start() 


car1 = ToyotaCar("prius", "hybrid")
print(car1.type)




#class decorators

class person:
    name = "anonymous"

    # def changename(obj, name):
    #     self.__class__.name = name


    @classmethod
    def welcome(cls,name):
       cls.name = name

p1 = person()
p1.changename("azhar")
print(p1.name)
print(person.name)



#property decorator

class Student:
    def __init__(self, phy, chem, math):
        self.phy = phy
        self.chem = chem
        self.math = math

    @property
    def percentage(self):
        return str((self.phy + self.chem + self.math) / 3) + "%"


stu1 = Student(98, 97, 99)
print(stu1.percentage)

stu1.phy = 86
print(stu1.percentage)
