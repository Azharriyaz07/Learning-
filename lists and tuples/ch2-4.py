# Input a student's name and marks, then print: "Name: ___, Marks: ___"?

name = input("Enter student's name: ")
marks = input("Enter marks: ")

print("Name:", name, ", Marks:", marks, sep="")

# Input a string and print its first and last character?

text = input("enter a string:")
print("first character:",text[0])
print("last character:",text[-1])

# Input a number and check whether it is positive, negative, or zero?

num=float(input("enter a number: "))
if num > 0:
    print("positive num")
elif num == 0:
    print("xero")
else:
    print("negative num")

# Input 5 numbers, store them in a list, and print the largest number?

num1 = int(input("enter 1number:"))
num2 = int(input("enter 2number:"))
num3 = int(input("enter 3number:"))
num4 = int(input("enter 4number:"))
num5 = int(input("enter 5number:"))
numbers= [num1,num2,num3,num4,num5]
print("largest number:",max(numbers))

# Create a tuple of 5 numbers and print the smallest value?

tup = (2,3,4,5,6)
print("smallest number:",min(tup))

# Write a program to count vowels in a string?
program = input("enter a string: ")
count = 0
for ch in program:
    if ch in "aeiouAEIOU":
        count+=1
print("no of vowels:", count)

# Input a word and check whether it is a palindrome?

text = input("Enter a word: ")

if text == text[::-1]:
    print("palindrome")
else:
    print("not palindrome")

# Take 4 student marks in a list and print the average marks?

marks = [10,20,30,40]
average = sum(marks)/len(marks)
print(average)

# Write a program to sort a list of numbers in ascending order?

numbers = [3,4,2,6,7,8]
numbers.sort()
print(numbers)

# Create a tuple of subject names and print its length?

subject_names = ("enlish","urdu","science","math")
print(len(subject_names))

# Input a sentence and count how many spaces it has?

text = input("enter a sentence:")
space_count = text.count(" ")
print("number of spaces:",space_count)
