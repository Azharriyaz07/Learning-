# set = {"9","9.0"}
# print(set)

#intersection in sets--->

numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
result = {x**2 for x in numbers if x %2== 0}
print(result)

num = 5
result = {x for x in range(num, 101, num)}
print(result)

my_list = [1, 2, 3, 2, 1, 4, 5, 3]
result = set (my_list)
print(result)

string_1 = "hello"
string_2 = "world"
result = set(string_1) | set(string_2)
print (result)


list_of_sets = [{1, 2, 3}, {3, 4, 5}, {3,5, 6, 7}]
result = set.intersection(*list_of_sets)
print (result)

# Find the intersection of multiples of 2 numbers

def find_intersection(num1, num2, limit):
 
    if num1 == 0 or num2 == 0:
        return set()
 
    multiples_num1 = {i for i in range(num1, limit + 1, num1)}
 
    multiples_num2 = {i for i in range(num2, limit + 1, num2)}
 
    return multiples_num1 & multiples_num2
    
    
print(find_intersection(3, 5, 20))