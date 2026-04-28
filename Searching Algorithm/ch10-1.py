#Linear Search Algorithm:

def linear_search(lst, target):
   
   for index, value in enumerate(lst):
        if value == target:
            return index
        
   return None

result = linear_search([1, 2, 3, 4, 5], 4)
print("found at index:", result)
   

result  = linear_search(["apple", "banana", "cherry"], "banana")
print("found at index:", result)

