#recursive function
def show(n):
    if (n==0):#(base case)(similar like stoping condition in loops)
        return
    print(n)
    show(n-1)

show(5)


#factorial n!

def fact(n):
    if (n ==1 or n ==0):
        return 1
    else:
        return n*fact(n-1)
print(fact(9))


# Write a recursive function to calculate the sum of first n natural numbers?

def sum_n(n):
    if n == 1:      # base case
        return 1
    return n + sum_n(n-1)
print(sum_n(100))



def print_list(list, idx=0):
    if(idx == len(list)) :
       return
    print(list[idx])
    print_list(list, idx+1)

fruits = ["mango", "litchi", "apple", "banana"]
print_list (fruits)
