def average_number(a,b,c):
    average = (a+b+c)/3
    print(average)
    return average
average_number(98,97,95)



def cal_prod(a , b =2):#(default argument at a)
    print(a*b)
    return a*b
cal_prod(1)
 
nums = [1,2,3,4,5,6,6,7]
states = ["kashmir","banglore","mp","up","mumbai","ladakh"]
def print_len(list):
    print(len(list))
print_len(nums )

def print_list(list):
    for item in list:
        print(item , end= "")
print_list(states)
print()

def cal_fact(n):
    fact = 1
    for i in range(1, n+1):
        fact *= i
    print(fact)
cal_fact(9)

 
def converter(usd_val):
    inr_val = usd_val * 84
    print(usd_val,"USD:" ,inr_val, "INR" )
print(converter(100))

n = int(input("enter no:"))
def odd_or_even(n):
    if n % 2==0:
        print("EVEN")
    else:
        print("ODD")
        
odd_or_even(n)



