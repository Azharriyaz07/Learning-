# import builtins

# builtins_names = dir(builtins)
# print("First 100 Built-in names:", builtins_names[:100])
# help(PermissionError)


#try & except

try:
    i = 0
    j  =10/i
except:
    print("Exception caught!")
    j = 0
print(j)

#try & except & except

try:
    i = 1
    j  =10/i
    values = [1,'1']
    print(sum(values))
except TypeError:
    print("TypeError")
    j = 0
except ZeroDivisionError:
    print("ZeroDivisionError")
    j = 0
print(j)
print("End")

#else and finally

try:
    i = 1
    j  =10/i
except Exception as error:
    print( error)
    j = 0
else:
    print("Else")
finally:
    print("Finally")
print(j)
print("End")




