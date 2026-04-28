#for loop

str = "azhar is cool guy"

for char in str:
    print(char)

else:
    print('happly ever')


nums = [1,4,9,16,25,36,49,64,81,100]

for el in nums:
    print(el)


nums = (1,4,9,25,36,49,64,81,100)  #(linear search, checking elements one by one )
x = 36
idx = 0
for el in (nums):
    if(el == x):
        print("found at idx:",idx)
        break
    else:
        print("finding...")
    idx+=1