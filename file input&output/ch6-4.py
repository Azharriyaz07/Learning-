def check_for_line():
    word = "programming"
    data = True
    line_no = 1
    with open("practice.set", "r") as f:
        while data:
            data = f. readline()
            if (word in data):
                print (line_no)
                return
            line_no += 1
    return -1
check_for_line()



count = 0
with open("practice.set", "r") as f:
    data = f.read()

    nums = data.split(",")

    for val in nums:
        if(int(val) % 2 == 0):
            count += 1
print(count)