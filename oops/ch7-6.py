#1Q

class Circle:
    def __init__(self, radius):
        self.radius = radius

    def area(self):
        return 3.14 * self.radius ** 2

    def perimeter(self):
        return 2 * 3.14 * self.radius
    

c1 = Circle(21)
print("area of circle is:", c1.area())
print("perimeter of circle is:", c1.perimeter())

#2Q

class Employee:
    def __init__(self, role, department, salary):
        self.role = role
        self.department = department
        self.salary = salary

    def showDetails(self):
        print("role:", self.role)
        print("department:", self.department)
        print("salary:", self.salary)

# e1 = Employee("manager", "sales", 50000)
# e1.showDetails()

class engineer(Employee):
    def __init__(self, name , age):
        self.name = name
        self.age = age
        super().__init__("software engineer", "IT", 80000)
       

    def showDetails(self):
        super().showDetails()
        print("name:", self.name)
        print("age:", self.age)

eng1 = engineer("azhar", 25)
eng1.showDetails()


#3Q

class Order:
    def __init__(self, item, price):
        self.item = item
        self.price = price

    def __gt__(self, odr2):
        return self.price > odr2.price
            

odr1 = Order("chips", 50)
odr2 = Order("chocolate", 100)

print(odr1 > odr2)
    