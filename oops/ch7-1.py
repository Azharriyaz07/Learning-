# class Student:
#     def __init__(self, name, marks):
#         self.name = name
#         self.marks = marks
#     def get_average(self):
#         sum = 0
#         for val in self.marks:
#             sum += val
#         print("hi", self.name,"ur avg score is:",sum/3)

# s1 = Student("Alice",[85,75,95])
# s1.get_average()


class Account:
    def __init__(self, acc, bal):
        self.account_no = acc
        self.balance = bal

    def debit(self, amount):
        self.balance -= amount
        print("Rs:", amount, "was debited")
        print("total balance = ",self.get_balance())

    def credit(self, amount):
            self.balance += amount
            print("Rs:", amount, "was credited")
            print("total balance = ",self.get_balance())

    def get_balance(self):
        return self.balance

acc1 = Account(12345,10000)
acc1.debit(1000)
acc1.credit(500)
acc1.credit(40000)