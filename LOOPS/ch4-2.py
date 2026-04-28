# continue
i = 1
while i <=5:
    if(i == 3):
        i+=1
        continue #(skip this iteration)
    print(i)
    i+=1

# break
i = 1
while i <=5:
    if(i == 3):
        break #(ends codes here at this iteration)
    print(i)
    i+=1
 
#even numbers 
i = 1
while i <=10:
    if(i%2 == 0): #(check for even numbers)
        i+=1
        continue #(skips the even numbers here)
    print(i)
    i+=1


# #odd numbers
i = 1
while i <=10:
    if(i%2 != 0): #(check  for odd numbers)
        i+=1
        continue #(skips the odd numbers here)
    print(i)
    i+=1