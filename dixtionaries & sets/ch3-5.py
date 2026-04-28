# Create a dictionary of 5 students with their marks. Print the name of the student with highest marks.
students = {
    "azhar":90,
    "uzair":80,
    "arfat":70,
    "pupa":60,
    "dad":50
}
top_student = max(students, key=students.get)
print(top_student)

# Count frequency of each character in a string using a dictionary.

text = "hello"
freq = {}

for char in text:
    if char in freq:
        freq[char]+=1
    else:
        freq[char]=1
print(freq)

# Merge two dictionaries. If keys overlap, add their values.

d1 = {"a": 10, "b": 20, "c": 30}
d2 = {"b": 5, "c": 15, "d": 40}

# Start with all items from d1
result = {}

for key in d1:
    result[key] = d1[key]

# # Now add items from d2
for key in d2:
    if key in result:
        # If key already exists, add values
        result[key] = result[key] + d2[key]
    else:
        # If key is new, just add it
        result[key] = d2[key]

print(result)

#2

from collections import Counter

d1 = {"a": 10, "b": 20, "c": 30}
d2 = {"b": 5, "c": 15, "d": 40}

result = dict(Counter(d1) + Counter(d2))
print(result)

# Given a dictionary, print only keys whose values are greater than 50?

my_dict = {
    "azhar": 90,
    "uzair": 45,
    "arfat": 72,
    "pupa": 30,
    "dad": 55
}

for key, value in my_dict.items():
    if value > 50:
        print(key)

    
# Invert a dictionary (values become keys, keys become values)?

my_dict = {
    "azhar": "name",
    "uzair": "bro",
    "arfat": "aunty",
    "pupa": "sweeper",
    "dad": "don"
}

swapped_dict = {}

for key, value in my_dict.items():
    swapped_dict[value] = key

print(swapped_dict)

# Check if a key exists in a dictionary without using in directly (try get() logic)?

my_dict = {
    "name": "Azhar",
    "age": 21,
    "city": "Mumbai"
}

user_key = input("Enter key to check: ")

value = my_dict.get(user_key)

if value is None:
    print("Key does not exist")
else:
    print("Key exists")



