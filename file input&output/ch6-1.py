# reading a file 
# f = open("demo.txt", "r")
# data = f.read()
# print(data)

# line1 = f.readline()#it will read the first line of the file and move the cursor to the next line
# print(line1)

# line2 = f.readline()#it will read the second line of the file and move the cursor to the next line
# print(line2)

# f.close()

#writing to a file, it also creates the file if it doesn't exist
f = open("demo.txt", "r+")
f.write("abc")
f.write(())
f.close()
