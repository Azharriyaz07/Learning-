tup = ("C","D","A","A","B","B","A")
print(tup.count("A"))


#List Comprehension:it is a very poerful tool in list manipulation. It allows us to create new lists based on existing lists in a very concise and readable way.
#1
numbers = ['zero','one','two','three','four','five','six','seven','eight','nine']

numbers_length_four = [number for number in numbers if len(number) == 4]
print(numbers_length_four)

#2
names = ['Alice', 'Bob', 'Charlie', 'David', 'Eve']
result = [name for name in names if 'e' in name]
print(result)

#3
numbers = [1,2,3,4,5,6,7,8,9]
result = [num for num in numbers if num%2 == 0]
print(result)

#4
sentence = ["This is a sentence.", "Another sentence here.", "Python is great!"]
result = [char for char in sentence if char.lower() in 'aeiou']
print(result)

#5
original_list = [1, 2, 3, 4, 5]
result = [num**2 for num in original_list]
print(result)

#6
numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
result = [num**2 for num in numbers if num % 2 == 0]
print(result)

#7
numbers= [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
result = ['even' if num % 2 == 0 else 'odd' for num in numbers]
print(result)

#8
sentence = 'hello world! my name is azhar'
result = [len(word) for word in sentence.split()]
print(result)


#9
def slice_and_double(numbers, a, b):
    # Step 2: Adjust the start index if it's negative.
    if a < 0:
        a = 0
 
    # Step 3: Adjust the end index if it exceeds the list's length.
    if b > len(numbers):
        b = len(numbers)
    
    # Step 4: Slice the list.
    sliced_part = numbers[a:b]
    
    # Step 5: Double each element in the sliced part.
    doubled_slice = [x * 2 for x in sliced_part]
    
    # Step 6: Replace the original slice with the doubled slice.
    numbers[a:b] = doubled_slice
    
    # Step 7: Return the modified list.
    return numbers


print(slice_and_double([1, 2, 3, 4, 5], 1, 4)) 
