i = 1
while i <=100:
    print(i)
    i+=1


i = 100
while i >=1:
    print(i)
    i-=1


n = int(input("enter number:"))
i = 1
while i<=10:
    print(n*i)
    i+=1



nums = [1,4,9,16,25,36,49,64,81,100]
# traverse
idx= 0
while idx < len(nums):
    print(nums[idx])
    idx+=1


nums = (1,4,9,25,36,49,64,81,100)
x = 36
i = 0
while i < len(nums):
    
    if(nums[i] == x):
        print("found at idx:",i)
    else:
        print("finding...")
    i +=1