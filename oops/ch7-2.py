#delete an object

# class Student:

#     def __init__(self, name):

#         self.name = name
# s1 = Student("azhar")
# print(s1.name)
# del s1.name
# print(s1.name)

#private members
# class Account:
#     def __init__(self, acc_no, acc_pass):
#         self.acc_no = acc_no
#         self._acc_pass = acc_pass

#     def reset_pass(self):
#         print(self._acc_pass)


# acc1 = Account("12345", "abcde")

# print(acc1.acc_no)
# print(acc1.reset_pass())

#this symbol(__)this is basically done to prevent exposing our attribute outside of the class
class Person:
    __name = "anonymous"

    def hello(self):
        print("hello person!")

    def welcome(self):
        self.hello()


p1 = Person()
p1.welcome()
