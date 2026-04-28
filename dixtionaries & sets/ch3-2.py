# set= {"python","java","c++","python","javascript","java","python","java","c++","c"}

# print(set)
# print(len(set))

#use set.union--->

list_of_sets_1 = [set([1, 2, 3]), set([3, 4, 5]), set([5, 6])]

list_of_sets_2 = [set([5, 6]), set([7, 8])]

# union_result_1 = set.union(*list_of_sets_1)
# union_result_2 = set.union(*list_of_sets_2)

# print(union_result_1)
# print(union_result_2)

# union_result = union_result_1.union(union_result_2)

union_result = set.union(*list_of_sets_1,*list_of_sets_2)

#similar functions exist for union and difference
print(union_result)