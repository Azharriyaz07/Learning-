numbers = []

numbers.append(1)
numbers.append(2)
numbers.append(3)
numbers.append(4)


print("queue after enqueuing:", numbers)#push from stack

print("Dequeued element:", numbers.pop(0 ))#pop from stack

print("front of queue:", numbers[0])#top from stack

print("Is queue empty?", not bool(numbers))#isEmpty from stack


