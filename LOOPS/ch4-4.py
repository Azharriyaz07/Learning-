for i in range (10):#range (stop)
    print(i)

for i in range (2,10):#range ( start,stop)
    print(i)

for i in range (2,10,2):#range ( start,stop,step)
    print(i)



for i in range (100,0,-1):
    print(i)

n = int(input("enter number:"))#multiplication table (using for loop)
for i in range (1,11): 
    print(n*i)  


n = int(input("enter number:")) #(factorial of first n numbers)(using while loop)
i = 1
fact = 1
while i<=n:
    fact*=i
    i+=1
print("factorial of first", n,"natural number is:",fact)


n = int(input("enter number:")) #(sum of first n numbers)(using while loop)
i = 1
sum = 0
while i<=n:
    sum+=i
    i+=1
print("sum of first", n,"natural number is:",sum)

n = int(input("enter number:")) #(factorial of first n numbers)(using for loop)
i = 1
fact = 1
for i in range (1,n+1):
    fact*=i
print("factorial of first", n,"natural number is:",fact)
