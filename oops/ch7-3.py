#Inheritance
#(This  is single inheritance)
class Car:
    @staticmethod
    def start():
        print("car started..")

    @staticmethod
    def stop():
        print("car stopped.")


class ToyotaCar(Car):
    def __init__(self, name):
        self.name = name


car1 = ToyotaCar("fortuner")
car2 = ToyotaCar("prius")

car1.start()


#This is multilevel inheritance

class Car:
    @staticmethod
    def start():
        print("car started..")

    @staticmethod
    def stop():
        print("car stopped.")


class ToyotaCar(Car):   #single level inheritance
    def __init__(self, name):
        self.name = name

class fortuner(ToyotaCar): #multilevel inheritance
    def __init__(self, type):
        self.type = type


car1 = fortuner("diesel")
car1.start()


# multiple inheritance

class A:
    varA = "welcome to class A"
class B:
    varB = "welcome to class B"
class C(A, B):
    varC = "welcome to class C"
c1 = C()
print(c1.varA)
print(c1.varB)
print(c1.varC)



