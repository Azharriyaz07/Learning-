# Print all prime numbers between 1 and 100?
# for i in range (2,101): 
#     for j in range(2,i):
#         if i % j==0:
#             break
#     else:
#         print(i)
# # Count how many digits are in a number using a while loop.

# n = int(input("enter number:"))
# # n = abs(n).                         #(for negative numbers)
# if n == 0:
#     count = 1
# else:
#     count = 0
# while n > 0:
#     n = n // 10
#     count +=1
# print("digits:",count)    

# Use nested for loops to print this pattern:
# *
# **
# ***
# ****
# *****

# for i in range(1,6):
#     for j in range(i):
#         print("*", end="")
#     print()

# # 1
# # 12
# # 123
# # 1234
# # 12345


# for i in range(1,6):
#     for j in range(1,i+1):
#         print(j, end="")
#     print()


# Keep asking for a password using while until the correct one is entered.?

# correct_password = "abc123"
# password = input("Enter password: ")

# while password != correct_password:
#     print("Wrong password")
#     password = input("Enter password again: ")

# print("Access granted")


# n = int(input("enter number:"))
# count = 0
# while n > 0:
#     n = n // 10
#     count +=1
# print("digits:",count) 